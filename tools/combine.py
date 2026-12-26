#!/usr/bin/env python3
"""Merge the per-activation collections into the combined collections.

    python3 tools/combine.py --out DIR

Reads the per-activation GeoParquet of every activation and writes
OUT/combined/<id>/<id>.parquet for each collection in COMBINED, with the
activation's category, countries, name and times as extra columns
(schema.COMBINED_COLUMNS). Writes manifest/combined/<id>.json, the same kind
of record stage.py writes.

With --incremental CODES the current combined file in OUT (the sync downloads
it from the bucket) keeps every row except those of CODES, whose rows are read
again from their per-activation files. The current file is streamed one row
group at a time (the observed-events file is several GB, more than a CI
runner can hold in memory): its kept rows stay in their Hilbert order and the
new rows, Hilbert-ordered among themselves, follow. The statistics of the
record are then computed with DuckDB over the written file.

Guard: the combined row count equals the sum of the rows taken from the
inputs.

Column names that differ only by case (`Shape_Area` in one package,
`SHAPE_Area` in another) become one column, spelled as in the current
combined file, else as first met in activation order (fold_case()). DuckDB
matches names without regard to case, so two such columns could not both be
queried.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402
from stage import hilbert_sort, merge  # noqa: E402

RECORDS = layout.ems.ROOT / "manifest" / "combined"
# id: (family, source layers kept or None for all, title)
COMBINED = {
    "observed-events": ("observed-event", None,
                        "All observed events (flood, fire, landslide and other hazard extents)"),
    "built-up-damage": ("built-up", None, "All built-up areas and their damage grading"),
    "areas-of-interest": ("analysis-extent", ("areaOfInterestA",),
                          "All areas of interest (the extent of each map set)"),
}


def main() -> int:
    import geopandas as gpd
    import pandas as pd

    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--only", default="", help="combined collection ids")
    ap.add_argument("--incremental", default="",
                    help="activation codes: replace only their rows in the current combined files")
    args = ap.parse_args()
    only = {c for c in args.only.split(",") if c}
    inc = {c.strip().upper() for c in args.incremental.split(",") if c.strip()}
    acts = {p.stem: json.loads(p.read_text()) for p in layout.MANIFEST.glob("EMSR*.json")}
    RECORDS.mkdir(parents=True, exist_ok=True)
    for cid, (fam, keep, _title) in COMBINED.items():
        if only and cid not in only:
            continue
        dest = args.out / "combined" / cid / f"{cid}.parquet"
        frames, expect, members = [], 0, []
        for p in sorted(layout.COLLECTIONS.glob(f"*-{fam}.json")):
            r = json.loads(p.read_text())
            if inc and r["activation"] not in inc:
                continue
            g = gpd.read_parquet(args.out / r["path"] / f"{r['collection']}.parquet")
            g = g.drop(columns=[c for c in ("bbox",) if c in g.columns])
            if keep:
                g = g[g["source_layer"].isin(keep)]
            if g.empty:
                continue
            frames.append(pd.DataFrame(with_activation(g, acts[r["activation"]])))
            expect += len(g)
            members.append(r["collection"])
        dest.parent.mkdir(parents=True, exist_ok=True)
        current = []
        if inc and dest.exists():
            import pyarrow.parquet as pq
            current = pq.read_schema(dest).names
        frames = fold_case(frames, current)
        if inc:
            rows = stream_incremental(dest, inc, frames, expect)
        else:
            g = merge(frames)
            if len(g) != expect:
                raise SystemExit(f"{cid}: {len(g)} rows, expected {expect}")
            g = hilbert_sort(g)  # rows with no geometry are kept, last
            write(g, dest)
            rows = len(g)
        rec = {"collection": cid, "family": fam, "path": f"combined/{cid}", **stats(dest),
               "built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        if rec["rows"] != rows:
            raise SystemExit(f"{cid}: {rec['rows']} rows written, expected {rows}")
        (RECORDS / f"{cid}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        print(f"{cid}: {rec['rows']} rows from {rec['activations']} activations", flush=True)
    return 0


def fold_case(frames: list, current: list[str] = ()) -> list:
    """FRAMES with the column names that differ only by case made one.

    The spelling is that of CURRENT (the columns of the combined file) when
    it has one, else the first met. A frame that holds two spellings keeps
    the first non-null value of each row.
    """
    canon: dict[str, str] = {}
    for n in current:
        canon.setdefault(n.lower(), n)
    for f in frames:
        for n in f.columns:
            canon.setdefault(n.lower(), n)
    out = []
    for f in frames:
        odd = [n for n in f.columns if canon[n.lower()] != n]
        if odd:  # only these few frames are copied
            f = f.copy()
            for n in odd:
                c = canon[n.lower()]
                if c in f.columns:
                    f[c] = f[c].where(f[c].notna(), f[n])
                    f = f.drop(columns=[n])
                else:
                    f = f.rename(columns={n: c})
        out.append(f)
    return out


def with_activation(g, a: dict):
    """The activation columns (schema.COMBINED_COLUMNS) on every row."""
    import pandas as pd
    g = g.copy()
    g.insert(1, "category", a["category"])
    g.insert(2, "subcategory", a.get("subCategory"))
    g.insert(3, "countries", [list(a["countries"])] * len(g))
    g.insert(4, "activation_name", a["name"])
    g.insert(5, "event_time", pd.Series(
        pd.Timestamp(a["eventTime"], tz="UTC") if a.get("eventTime") else pd.NaT,
        index=g.index, dtype="datetime64[ns, UTC]"))
    g.insert(6, "activation_time", pd.Series(pd.Timestamp(a["activationTime"], tz="UTC"),
                                             index=g.index, dtype="datetime64[ns, UTC]"))
    g.insert(7, "activation_year", int(a["activationTime"][:4]))
    return g


def write(g, dest: Path) -> None:
    tmp = dest.with_suffix(".parquet.tmp")
    g.to_parquet(tmp, index=False, compression="zstd", schema_version="1.1.0",
                 write_covering_bbox=True, row_group_size=100_000)
    os.replace(tmp, dest)


def _target_type(a, b):
    import pyarrow as pa
    if a == b:
        return a
    if pa.types.is_null(a):
        return b
    if pa.types.is_null(b):
        return a
    num = (pa.types.is_integer, pa.types.is_floating)
    if any(f(a) for f in num) and any(f(b) for f in num):
        return pa.float64()
    if pa.types.is_timestamp(a) and pa.types.is_timestamp(b):
        return pa.timestamp("us", tz="UTC")
    return pa.large_string()


def stream_incremental(dest: Path, inc: set[str], frames: list, expect_new: int | None = None) -> int:
    """Rewrite DEST without the rows of INC, then append FRAMES; returns rows.

    Guard: before DEST is replaced, the rows written must equal the rows of
    DEST outside INC (counted by DuckDB) plus EXPECT_NEW (the rows read from
    the per-activation files; the rows of FRAMES when not given).

    Streams DEST one row group at a time. Columns whose types differ between
    the current file and the new rows take a common type (float64 for mixed
    numbers, text otherwise); a column only one side has is null on the other.
    """
    import json as _json
    import tempfile

    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq

    import duckdb
    old = pq.ParquetFile(dest)
    old_schema = old.schema_arrow
    codes = ",".join("'" + c.replace("'", "") + "'" for c in sorted(inc)) or "''"
    kept = duckdb.connect().execute(
        f"SELECT count(*) FROM read_parquet('{dest}') WHERE activation IS NULL "
        f"OR activation NOT IN ({codes})").fetchone()[0]
    expected = kept + (expect_new if expect_new is not None else sum(len(f) for f in frames))
    new_path = None
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmpdir:
        sources = [old]
        if frames:
            g = hilbert_sort(merge(frames))
            new_path = Path(tmpdir) / "new.parquet"
            write(g, new_path)
            sources.append(pq.ParquetFile(new_path))
        # Target schema: the current file's columns in order, then new ones.
        # Names that differ only by case are one field, spelled as first met
        # (a file from before fold_case() can hold both spellings).
        canon: dict[str, str] = {}
        fields: dict[str, pa.DataType] = {}
        for src in sources:
            for f in src.schema_arrow:
                c = canon.setdefault(f.name.lower(), f.name)
                fields[c] = _target_type(fields[c], f.type) if c in fields else f.type
        order = [n for n in fields if n not in ("geometry", "bbox")] + ["geometry", "bbox"]
        schema = pa.schema([pa.field(n, fields[n]) for n in order])
        # GeoParquet metadata: the current file's, with the bbox widened to
        # take in the new rows (a bbox may be larger than the data).
        geo = _json.loads(old_schema.metadata[b"geo"])
        for src in sources[1:]:
            ngeo = _json.loads(src.schema_arrow.metadata[b"geo"])
            ob, nb = geo["columns"]["geometry"].get("bbox"), ngeo["columns"]["geometry"].get("bbox")
            if ob and nb:
                geo["columns"]["geometry"]["bbox"] = [min(ob[0], nb[0]), min(ob[1], nb[1]),
                                                      max(ob[2], nb[2]), max(ob[3], nb[3])]
            gtypes = set(geo["columns"]["geometry"].get("geometry_types", []))
            gtypes |= set(ngeo["columns"]["geometry"].get("geometry_types", []))
            geo["columns"]["geometry"]["geometry_types"] = sorted(gtypes)
        schema = schema.with_metadata({b"geo": _json.dumps(geo).encode()})
        tmp = dest.with_suffix(".parquet.tmp")
        rows = 0
        drop = pa.array(sorted(inc))
        with pq.ParquetWriter(tmp, schema, compression="zstd") as w:
            for i, src in enumerate(sources):
                for batch in src.iter_batches(batch_size=100_000):
                    t = pa.Table.from_batches([batch])
                    if i == 0:
                        t = t.filter(pc.invert(pc.is_in(t["activation"], value_set=drop)))
                    cols = []
                    for f in schema:
                        parts = [t[n] if t[n].type == f.type else pc.cast(t[n], f.type)
                                 for n in t.column_names if canon[n.lower()] == f.name]
                        if not parts:
                            cols.append(pa.nulls(len(t), f.type))
                        elif len(parts) == 1:
                            cols.append(parts[0])
                        else:
                            cols.append(pc.coalesce(*parts))
                    t = pa.Table.from_arrays(cols, schema=schema)
                    rows += len(t)
                    w.write_table(t, row_group_size=100_000)
        if rows != expected:
            tmp.unlink()
            raise SystemExit(f"{dest.name}: {rows} rows written, expected {expected}; "
                             f"the current file is kept")
        os.replace(tmp, dest)
    return rows


def stats(dest: Path) -> dict:
    """The record fields of a combined file, computed by DuckDB over the file."""
    import duckdb
    import pyarrow.parquet as pq

    con = duckdb.connect()
    con.execute("SET enable_progress_bar = false")
    src = f"read_parquet('{dest}')"
    q = lambda sql: con.execute(sql).fetchall()  # noqa: E731
    rows, acts, xmin, ymin, xmax, ymax, first, last = q(
        f"SELECT count(*), count(DISTINCT activation), min(bbox.xmin), min(bbox.ymin), "
        f"max(bbox.xmax), max(bbox.ymax), min(activation_time), max(activation_time) FROM {src}")[0]
    cols = [f.name for f in pq.read_schema(dest)]
    con.execute("INSTALL spatial; LOAD spatial")
    gtypes = sorted(t for (t,) in q(f"SELECT DISTINCT ST_GeometryType(geometry)::VARCHAR FROM {src} "
                                    f"WHERE geometry IS NOT NULL") if t)

    def prof(c: str) -> dict:
        res = q(f'SELECT coalesce(CAST("{c}" AS VARCHAR), \'<null>\') AS v, count(*) AS n FROM {src} '
                f"GROUP BY 1 ORDER BY n DESC, v LIMIT 40")
        return {str(v): int(n) for v, n in res}
    names = {"POINT": "Point", "LINESTRING": "LineString", "POLYGON": "Polygon",
             "MULTIPOINT": "MultiPoint", "MULTILINESTRING": "MultiLineString",
             "MULTIPOLYGON": "MultiPolygon"}
    return {
        "rows": int(rows),
        "activations": int(acts),
        "bbox": [round(float(x), 6) for x in (xmin, ymin, xmax, ymax)],
        "geometry_types": sorted(names.get(t.upper(), t) for t in gtypes),
        "columns": [{"name": f.name, "type": str(f.type)} for f in pq.read_schema(dest)],
        "source_layers": prof("source_layer"),
        "profiles": {c: prof(c) for c in [*layout.PROFILED, "category"] if c in cols},
        "first_activation": str(first),
        "last_activation": str(last),
    }


if __name__ == "__main__":
    raise SystemExit(main())
