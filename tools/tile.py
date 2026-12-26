#!/usr/bin/env python3
"""Build one PMTiles archive per collection with tippecanoe.

    python3 tools/tile.py --out DIR [--only id,id] [--jobs N]

Reads OUT/<path>/<id>.parquet for each record in manifest/collections/ (and
the combined collections in manifest/combined/) and writes <id>.pmtiles next to
it, one tile layer named after the collection (a combined collection also
gets `<id>-points`, one point per feature). Rows with a null or empty
geometry are left out of the tiles; the GeoParquet keeps them. Combined
collections stop at zoom 10 (millions of polygons; the per-activation
collections have the full detail to zoom 14), which keeps the daily rebuild
of their tiles short. Tiles are in
Web Mercator; the GeoParquet keeps the source CRS.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

# Combined collections: zoom 0 to 10 only, no extension past it.
COMBINED_ARGS = ["-Z0", "-z10", "--drop-densest-as-needed", "--no-progress-indicator", "--quiet",
                 "--force"]
# Products cover one AOI at 1:5,000 to 1:50,000 scale, so the full detail is
# kept from z14. Below it tippecanoe drops the densest features of a tile
# that is too big, and adds zooms while it still drops any.
ARGS = ["-Z0", "-z14", "--drop-densest-as-needed", "--extend-zooms-if-still-dropping",
        "--no-progress-indicator", "--quiet", "--force"]
# Properties left out of the tiles: they describe the package, not the feature.
DROP = ["source_file", "product_version"]


# Columns of the `<id>-points` layer of a combined collection: one point per
# feature, for the world-scale zooms of its styles.
POINT_COLUMNS = ["activation", "category", "source_layer", "notation", "damage_gra", "value"]


def targets(out: Path, only: set[str]) -> list[tuple[str, Path]]:
    found = []
    combined = layout.ems.ROOT / "manifest" / "combined"
    for p in [*sorted(layout.COLLECTIONS.glob("*.json")), *sorted(combined.glob("*.json"))]:
        r = json.loads(p.read_text())
        if not only or r["collection"] in only:
            found.append((r["collection"], out / r["path"] / f"{r['collection']}.parquet"))
    return found


def tile(cid: str, src: Path) -> str | None:
    import geopandas as gpd
    try:
        g = gpd.read_parquet(src)
        g = g.drop(columns=[c for c in DROP if c in g.columns])
        # Rows with no geometry cannot be drawn (and FlatGeobuf refuses
        # them); the GeoParquet keeps them.
        g = g[~g.geometry.isna() & ~g.geometry.is_empty]
        for c in g.columns:
            if c != "geometry" and str(g[c].dtype).startswith(("datetime", "date")):
                g[c] = g[c].astype("string")
        with tempfile.TemporaryDirectory() as tmp:
            fgb = Path(tmp) / f"{cid}.fgb"
            g.to_file(fgb, driver="FlatGeobuf", engine="pyogrio")
            inputs = ["-L", f"{cid}:{fgb}"]
            if src.parent.parent.name == "combined":
                pts = g[[c for c in POINT_COLUMNS if c in g.columns]].copy()
                pts = gpd.GeoDataFrame(pts, geometry=g.geometry.representative_point(), crs=g.crs)
                pfgb = Path(tmp) / f"{cid}-points.fgb"
                pts.to_file(pfgb, driver="FlatGeobuf", engine="pyogrio")
                inputs += ["-L", f"{cid}-points:{pfgb}"]
            dest = src.with_suffix(".pmtiles")
            part = dest.with_suffix(".pmtiles.part.pmtiles")
            args = ARGS if src.parent.parent.name != "combined" else COMBINED_ARGS
            subprocess.run(["tippecanoe", "-o", str(part), *args, *inputs],
                           check=True, capture_output=True, text=True)
            os.replace(part, dest)
        return None
    except subprocess.CalledProcessError as exc:
        return f"{cid}: tippecanoe failed: {exc.stderr[-2000:]}"
    except Exception as exc:  # reported per collection
        return f"{cid}: {exc!r}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--only", default="")
    ap.add_argument("--jobs", type=int, default=8)
    args = ap.parse_args()
    only = {c for c in args.only.split(",") if c}
    todo = targets(args.out, only)
    with ProcessPoolExecutor(args.jobs) as pool:
        errs = [e for e in pool.map(tile, [t[0] for t in todo], [t[1] for t in todo]) if e]
    for e in errs:
        print(e)
    print(f"{len(todo) - len(errs)} of {len(todo)} tiled")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
