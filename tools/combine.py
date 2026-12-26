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
again from their per-activation files.

Guard: the combined row count equals the sum of the rows taken from the
inputs.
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
from stage import merge, profile  # noqa: E402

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
    import pyarrow.parquet as pq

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
        frames, expect, members = [], 0, []
        dest = args.out / "combined" / cid / f"{cid}.parquet"
        if inc:
            base = gpd.read_parquet(dest)
            base = base.drop(columns=[c for c in ("bbox",) if c in base.columns])
            base = base[~base["activation"].isin(inc)]
            expect += len(base)
            members += [f"{a.lower()}-{fam}" for a in base["activation"].unique()]
            frames.append(pd.DataFrame(base))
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
            a = acts[r["activation"]]
            g.insert(1, "category", a["category"])
            g.insert(2, "subcategory", a.get("subCategory"))
            g.insert(3, "countries", [list(a["countries"])] * len(g))
            g.insert(4, "activation_name", a["name"])
            g.insert(5, "event_time", pd.Series(
                pd.Timestamp(a["eventTime"], tz="UTC") if a.get("eventTime") else pd.NaT,
                index=g.index, dtype="datetime64[ns, UTC]"))
            g.insert(6, "activation_time", pd.Timestamp(a["activationTime"], tz="UTC"))
            g.insert(7, "activation_year", int(a["activationTime"][:4]))
            expect += len(g)
            members.append(r["collection"])
            frames.append(pd.DataFrame(g))
        g = merge(frames)
        if len(g) != expect:
            raise SystemExit(f"{cid}: {len(g)} rows, expected {expect}")
        g = g.iloc[g.hilbert_distance().argsort(kind="stable")].reset_index(drop=True)
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(".parquet.tmp")
        g.to_parquet(tmp, index=False, compression="zstd", schema_version="1.1.0",
                     write_covering_bbox=True, row_group_size=100_000)
        os.replace(tmp, dest)
        b = [float(x) for x in g.total_bounds]
        rec = {
            "collection": cid,
            "family": fam,
            "path": f"combined/{cid}",
            "rows": len(g),
            "activations": len({m.split("-")[0] for m in members}),
            "bbox": [round(x, 6) for x in b],
            "geometry_types": sorted(set(g.geom_type.dropna())),
            "columns": [{"name": f.name, "type": str(f.type)} for f in pq.read_schema(dest)],
            "source_layers": profile(g, "source_layer"),
            "profiles": {c: profile(g, c) for c in [*layout.PROFILED, "category"] if c in g.columns},
            "first_activation": str(g["activation_time"].min()),
            "last_activation": str(g["activation_time"].max()),
            "built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        (RECORDS / f"{cid}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        print(f"{cid}: {len(g)} rows from {rec['activations']} activations", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
