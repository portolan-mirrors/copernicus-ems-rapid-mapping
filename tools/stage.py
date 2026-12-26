#!/usr/bin/env python3
"""Convert the downloaded product packages to one GeoParquet per layer family.

    python3 tools/stage.py --work DIR --out DIR [--only EMSR939,...] [--jobs N]

For each activation in manifest/activations/, reads the GeoPackage in every
delivered product zip (DIR/zips/<code>/), and merges the layers of one family
(see FAMILIES) across all AOIs and products into
OUT/<path>/<collection>.parquet, where <path> is the collection's directory
under catalog/ (see layout.py).

Rows are copied unchanged (except that `area` and `elev` delivered as text,
some with a decimal comma, are read as numbers: decimal_comma()), geometry
is not repaired, and the CRS is kept
(every package is EPSG:4326, which old shapefiles write as
GCS_WGS_1984; stage.py fails on another CRS).
Columns added to every row name its origin: see ADDED in layout.py. For each
source id column of a layer (`or_src_id`, `dmg_src_id`), rows gain the
matching row of the package's `source` table as `<prefix>_src_*` columns,
for example `dmg_src_name`.

Guard: the merged row count must equal the sum of the source layer counts.

Writes manifest/collections/<collection>.json for each collection: rows,
bbox, columns, value counts of the styled columns, and the source layers.
make_catalog.py reads only these records, so the metadata can be
regenerated without the data.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import os
import re
import sys
import traceback
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

LAYER_RE = re.compile(r"^(?P<base>[a-zA-Z]+?)(?P<geom>[APL])?_v(?P<v>\d+)$")
# The package prefix of a shapefile name: EMSR656_AOI01_DEL_MONIT01_.
PREFIX_RE = re.compile(r"^EMSR\d+_AOI\d+_[A-Z]+_[A-Z0-9]+_")
SOURCE_RE = re.compile(r"^source_v\d+$")
SKIPPED = layout.ems.ROOT / "manifest" / "skipped.json"
SKIP_LAYERS = {"layer_styles", "layer_metadata"}
SOURCE_COLS = {"source_nam": "src_name", "src_date": "src_date", "source_tm": "src_time",
               "sensor_res": "src_resolution", "eventphase": "src_phase",
               "charter_id": "src_charter_id"}


def package_layers(zpath: Path):
    """[(layer name, vsi dataset, layer in dataset)] of one product package.

    Packages delivered since late 2023 hold a GeoPackage with every layer.
    Older ones hold one shapefile per layer (plus a GeoJSON copy, not read)
    and the source table as a dBase file. The GeoPackage is read when there
    is one.
    """
    import pyogrio
    with zipfile.ZipFile(zpath) as z:
        names = z.namelist()
    gpkgs = [n for n in names if n.lower().endswith(".gpkg")]
    if len(gpkgs) > 1:
        raise RuntimeError(f"{zpath.name}: {len(gpkgs)} GeoPackages")
    if gpkgs:
        vsi = f"/vsizip/{zpath}/{gpkgs[0]}"
        return [(str(n), vsi, str(n)) for n, _g in pyogrio.list_layers(vsi)]
    out = []
    for n in names:
        stem, dot, ext = n.rpartition(".")
        if ext.lower() not in ("shp", "dbf") or "/RTP/" in f"/{n}":
            continue
        layer = PREFIX_RE.sub("", stem.rsplit("/", 1)[-1])
        if ext.lower() == "dbf" and not SOURCE_RE.match(layer):
            continue  # the attribute table of a shapefile
        if ext.lower() == "shp" and f"{stem}.shx" not in names and f"{stem}.SHX" not in names:
            out.append((layer, restore_shx(zpath, stem, names), None))
            continue
        out.append((layer, f"/vsizip/{zpath}/{n}", None))
    if not out:
        raise RuntimeError(f"{zpath.name}: no GeoPackage and no shapefile")
    return out


def restore_shx(zpath: Path, stem: str, names: list[str]) -> str:
    """A local copy of a shapefile whose package has no .shx index.

    Some packages (for example EMSR702 AOI03 GRA MONIT01 v3) lack the .shx.
    The index holds only record offsets, so GDAL rebuilds it from the .shp
    (SHAPE_RESTORE_SHX); that needs a writable directory, so the parts are
    copied next to the zips first. Geometry and attributes are unchanged.
    """
    import pyogrio
    dest = zpath.parent.parent.parent / "shx-restored" / zpath.stem
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zpath) as z:
        for n in names:
            if n.rpartition(".")[0] == stem and n.rpartition(".")[2].lower() in ("shp", "dbf", "prj", "cpg"):
                (dest / n.rsplit("/", 1)[-1]).write_bytes(z.read(n))
    shp = dest / (stem.rsplit("/", 1)[-1] + ".shp")
    if not shp.with_suffix(".shx").exists():
        pyogrio.set_gdal_config_options({"SHAPE_RESTORE_SHX": "YES"})
        try:
            pyogrio.read_info(str(shp))  # opening it writes the .shx
        finally:
            pyogrio.set_gdal_config_options({"SHAPE_RESTORE_SHX": None})
    print(f"{zpath.name}: {shp.stem} has no .shx; rebuilt from the .shp", flush=True)
    return str(shp)


# Measures that some packages store as text: `area` with a decimal comma
# ("3159,401432" in EMSR717 AOI02 FEP, "2774,826851" in the
# maximumWaterExtentA layers of 2023), `elev` as "300" (EMSR751). The
# manual defines both as numbers (hectares, metres).
NUMERIC_TEXT = ("area", "elev")


def decimal_comma(g, where: str):
    """Read a decimal-comma text measure as a number; the digits are unchanged.

    Fails when a non-null value is not a number in either notation, so a
    real text column is never silently nulled.
    """
    import pandas as pd
    from pandas.api import types as pt
    for c in NUMERIC_TEXT:
        if c not in g.columns or pt.is_numeric_dtype(g[c]):
            continue
        text = g[c].astype("string").str.strip()
        num = pd.to_numeric(text.str.replace(",", ".", regex=False), errors="coerce")
        bad = text.notna() & (text != "") & num.isna()
        if bad.any():
            raise RuntimeError(f"{where}: {c} holds non-numeric text, e.g. {text[bad].iloc[0]!r}")
        g[c] = num.astype("float64")
    return g


def to_wgs84(g, where: str):
    """Keep EPSG:4326; accept a WGS 84 geographic CRS written without its code."""
    crs = g.crs
    if crs is not None and crs.to_epsg() == 4326:
        return g
    if crs is not None and crs.is_geographic and "WGS" in crs.name.upper().replace("_", " ") \
            and "84" in crs.name:
        return g.set_crs(4326, allow_override=True)
    raise RuntimeError(f"{where}: CRS {crs} is not EPSG:4326")


def read_package(zpath: Path, aoi: dict, prod: dict, code: str):
    """{family: [DataFrame, ...]} and the per-layer counts of one product."""
    import geopandas as gpd
    import pandas as pd
    import pyogrio

    layers = package_layers(zpath)
    sources = None
    for name, vsi, lyr in layers:
        if SOURCE_RE.match(name):
            sources = pyogrio.read_dataframe(vsi, layer=lyr, read_geometry=False)
    label = zpath.stem.split(f"{code}_AOI{aoi['number']:02d}_", 1)[-1]
    label = re.sub(r"_v\d+$", "", label)
    out: dict[str, list] = {}
    counts: list[dict] = []
    for name, vsi, lyr in layers:
        if name in SKIP_LAYERS or SOURCE_RE.match(name):
            continue
        m = LAYER_RE.match(name)
        if not m:
            raise RuntimeError(f"{zpath.name}: unexpected layer name {name}")
        g = pyogrio.read_dataframe(vsi, layer=lyr)
        if not isinstance(g, gpd.GeoDataFrame):
            raise RuntimeError(f"{zpath.name}:{name} has no geometry")
        n = len(g)
        counts.append({"layer": name, "rows": n})
        if n == 0:
            continue
        g = to_wgs84(g, f"{zpath.name}:{name}")
        g = decimal_comma(g, f"{zpath.name}:{name}")
        if g.geometry.name != "geometry":
            g = g.rename_geometry("geometry")
        # Rows of a layer with a source id gain that source's description.
        sid = [c for c in g.columns if c.endswith("_src_id")]
        if sources is not None and "src_id" in sources.columns:
            src = sources.rename(columns=SOURCE_COLS)
            src = src[["src_id", *[v for k, v in SOURCE_COLS.items() if k in sources.columns]]]
            src = src.drop_duplicates("src_id")
            for col in sid:
                pre = col[: -len("_src_id")]
                sub = src.rename(columns={c: f"{pre}_{c}" for c in src.columns if c != "src_id"})
                g = g.merge(sub, how="left", left_on=col, right_on="src_id", validate="m:1")
                g = g.drop(columns=["src_id"])
            if len(g) != n:
                raise RuntimeError(f"{zpath.name}:{name} source join changed the row count")
        base = m.group("base")
        g.insert(0, "activation", code)
        g.insert(1, "aoi_number", int(aoi["number"]))
        g.insert(2, "aoi_name", aoi["name"])
        g.insert(3, "product_type", prod["type"])
        g.insert(4, "product", label)
        g.insert(5, "monitoring_number", int(prod.get("monitoringNumber") or 0))
        g.insert(6, "product_version", int((prod.get("version") or {}).get("number") or 1))
        g.insert(7, "source_layer", base + (m.group("geom") or ""))
        g.insert(8, "source_file", zpath.name)
        out.setdefault(layout.family_of(base), []).append(pd.DataFrame(g))
    return out, counts


# Integer id columns. pyogrio reads an integer column that holds a null as
# float64, so these are cast back to a nullable integer when every value is
# integral.
INT_COLUMNS = {"or_src_id", "dmg_src_id", "aoi_number", "monitoring_number", "product_version"}


def _kind(series) -> str | None:
    """'int', 'float', 'bool', 'datetime', 'text', or None for an all-null column."""
    import pandas as pd
    from pandas.api import types as pt
    if series.isna().all():
        return None
    if pt.is_bool_dtype(series):
        return "bool"
    if pt.is_integer_dtype(series):
        return "int"
    if pt.is_float_dtype(series):
        return "float"
    if pt.is_datetime64_any_dtype(series):
        return "datetime"
    if isinstance(series.dtype, pd.DatetimeTZDtype):
        return "datetime"
    return "text"


def _text(v) -> str | None:
    import pandas as pd
    if v is None or (not isinstance(v, (list, tuple)) and pd.isna(v)):
        return None
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def _integral(series) -> bool:
    vals = series.dropna()
    return bool(((vals % 1) == 0).all()) if len(vals) else True


def merge(frames):
    """One GeoDataFrame from frames whose column types may differ.

    Numbers stay numbers: int and float merge to a nullable integer when every
    value is integral, else to float64; a column that is float in every frame
    stays float64 (except the ids in INT_COLUMNS). Datetimes merge in UTC. Only a column
    that mixes text with another kind becomes text, with integral floats
    written without `.0`.
    """
    import geopandas as gpd
    import pandas as pd

    kinds: dict[str, set] = {}
    for f in frames:
        for c in f.columns:
            if c != "geometry":
                k = _kind(f[c])
                kinds.setdefault(c, set())
                if k:
                    kinds[c].add(k)
    target: dict[str, str] = {}
    for c, ks in kinds.items():
        if not ks:
            continue
        if ks <= {"int", "float", "bool"} and ks != {"bool"}:
            if ks == {"float"} and c not in INT_COLUMNS:
                continue  # a float column stays float, even with whole values
            vals = pd.concat([f[c] for f in frames if c in f.columns])
            target[c] = "Int64" if _integral(pd.to_numeric(vals, errors="coerce")) else "float64"
        elif ks == {"datetime"}:
            target[c] = "datetime"
        elif len(ks) > 1 or "text" in ks:
            target[c] = "text" if len(ks) > 1 else ""
    fixed = []
    for f in frames:
        f = f.copy()
        for c, t in target.items():
            if c not in f.columns:
                continue
            if t in ("Int64", "float64"):
                f[c] = pd.to_numeric(f[c], errors="coerce").astype(t)
            elif t == "datetime":
                f[c] = pd.to_datetime(f[c], utc=True)
            elif t == "text":
                f[c] = f[c].map(_text).astype("string")
        fixed.append(f)
    df = pd.concat(fixed, ignore_index=True, sort=False)
    for c in INT_COLUMNS & set(df.columns):
        if df[c].dtype.kind == "f" and _integral(df[c]):
            df[c] = df[c].astype("Int64")
    order = [c for c in layout.ADDED if c in df.columns]
    order += [c for c in df.columns if c not in order and c != "geometry"] + ["geometry"]
    return gpd.GeoDataFrame(df[order], geometry="geometry", crs="EPSG:4326")


def profile(g, col: str, limit: int = 40) -> dict:
    vc = g[col].astype("string").fillna("<null>").value_counts()
    # Most rows first, ties by value, so that staging again gives the same record.
    items = sorted(((str(k), int(v)) for k, v in vc.items()), key=lambda kv: (-kv[1], kv[0]))
    return dict(items[:limit])


def stage_activation(code: str, work: Path, out: Path) -> list[dict]:
    import pyarrow.parquet as pq
    rec = json.loads((layout.MANIFEST / f"{code}.json").read_text())
    skipped = json.loads(SKIPPED.read_text()) if SKIPPED.exists() else {}
    missing: list[str] = []
    fams: dict[str, list] = {}
    layer_counts: dict[str, int] = {}
    files: dict[str, list] = {}
    for aoi, prod in layout.delivered(rec):
        zpath = work / "zips" / code / prod["downloadPath"].rsplit("/", 1)[-1]
        if not zpath.exists():
            if prod["downloadPath"] in skipped:
                missing.append(zpath.name)  # the backend refused it: see manifest/skipped.json
                continue
            raise RuntimeError(f"{zpath} missing: run tools/fetch.py")
        got, counts = read_package(zpath, aoi, prod, code)
        for fam, frames in got.items():
            fams.setdefault(fam, []).extend(frames)
            files.setdefault(fam, []).append(zpath.name)
        for c in counts:
            fam = layout.family_of(LAYER_RE.match(c["layer"]).group("base"))
            layer_counts[fam] = layer_counts.get(fam, 0) + c["rows"]
    records = []
    built = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for fam, frames in sorted(fams.items()):
        g = merge(frames)
        if len(g) != layer_counts[fam]:
            raise RuntimeError(f"{code} {fam}: {len(g)} rows, source layers hold {layer_counts[fam]}")
        g = hilbert_sort(g)
        cid = layout.collection_id(code, fam)
        rel = layout.collection_dir(rec, fam)
        dest = out / rel / f"{cid}.parquet"
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(".parquet.tmp")
        g.to_parquet(tmp, index=False, compression="zstd", schema_version="1.1.0",
                     write_covering_bbox=True, row_group_size=50_000)
        os.replace(tmp, dest)
        b = [float(x) for x in g.total_bounds]
        records.append({
            "collection": cid,
            "activation": code,
            "family": fam,
            "path": str(rel),
            "rows": len(g),
            "bbox": [round(b[0], 6), round(b[1], 6), round(b[2], 6), round(b[3], 6)],
            "geometry_types": sorted(set(g.geom_type.dropna())),
            "columns": [{"name": f.name, "type": str(f.type)} for f in pq.read_schema(dest)],
            "source_layers": profile(g, "source_layer"),
            "source_files": sorted(set(files[fam])),
            "profiles": {c: profile(g, c) for c in layout.PROFILED if c in g.columns},
            "missing_packages": missing,
            "built": built,
        })
    return records


def run(code: str, work: Path, out: Path):
    try:
        return code, stage_activation(code, work, out), None
    except Exception:  # reported per activation, the others continue
        return code, [], traceback.format_exc()


def hilbert_sort(g):
    """Rows in Hilbert order; rows with a null or empty geometry (kept, as
    delivered) go last, in their original order."""
    import numpy as np
    ok = ~g.geometry.isna() & ~g.geometry.is_empty
    key = np.full(len(g), np.iinfo(np.int64).max, dtype=np.int64)
    if ok.any():
        key[ok.to_numpy()] = g[ok].hilbert_distance(total_bounds=g[ok].total_bounds).to_numpy()
    return g.iloc[np.argsort(key, kind="stable")].reset_index(drop=True)


def replace_records(code: str, records: list[dict], out: Path,
                    collections: Path | None = None) -> None:
    """Write an activation's new collection records over its old ones.

    A family no longer produced loses its record and its local files under
    OUT, so a full upload does not send them (the bucket keeps its copy).
    """
    collections = collections or layout.COLLECTIONS
    new = {r["path"] for r in records}
    for old in collections.glob(f"{code.lower()}-*.json"):
        gone = json.loads(old.read_text())["path"]
        if gone not in new and (out / gone).is_dir():
            shutil.rmtree(out / gone)
        old.unlink()
    for r in records:
        (collections / f"{r['collection']}.json").write_text(
            json.dumps(r, indent=1, ensure_ascii=False) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--only", default="")
    ap.add_argument("--jobs", type=int, default=8)
    args = ap.parse_args()
    only = {c.strip().upper() for c in args.only.split(",") if c.strip()}
    codes = sorted(p.stem for p in layout.MANIFEST.glob("EMSR*.json") if not only or p.stem in only)
    layout.COLLECTIONS.mkdir(parents=True, exist_ok=True)
    failed = []
    with ProcessPoolExecutor(args.jobs) as pool:
        for code, records, err in pool.map(run, codes, [args.work] * len(codes),
                                           [args.out] * len(codes)):
            if err:
                print(f"FAIL {code}\n{err}", flush=True)
                failed.append(code)
                continue
            replace_records(code, records, args.out)
            print(f"{code}: {len(records)} collections, {sum(r['rows'] for r in records)} rows",
                  flush=True)
    print(json.dumps({"failed": failed}))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
