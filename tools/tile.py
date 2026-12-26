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
import math
import os
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

# Combined collections: zoom 0 to 10 only, no extension past it, and no
# drop rate (-r1): the points layer must show every activation's features on
# a world map; only tiles that are too big drop their densest features.
COMBINED_ARGS = ["-Z0", "-z10", "-r1", "--drop-densest-as-needed", "--no-progress-indicator", "--quiet",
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


def chunks(src: Path, batch_rows: int = 20_000):
    """The drawable rows of SRC as GeoDataFrames of at most BATCH_ROWS rows.

    Streams the GeoParquet one batch at a time, so a file of several GB
    (the combined observed events) never sits in memory whole. Drops the
    DROP columns and the rows with a null or empty geometry (they cannot be
    drawn, and FlatGeobuf refuses them; the GeoParquet keeps them), and
    writes datetimes as text. Coordinates are reduced to 2D.
    """
    import geopandas as gpd
    import pyarrow.parquet as pq
    import shapely

    import pyarrow as pa

    f = pq.ParquetFile(src, pre_buffer=False)
    cols = [n for n in f.schema_arrow.names if n not in DROP and n != "bbox"]
    for batch in f.iter_batches(batch_size=batch_rows, columns=cols, use_threads=False):
        pa.default_memory_pool().release_unused()
        df = batch.to_pandas()
        # Tiles are 2D; some layers mix 2D and 3D coordinates, which
        # FlatGeobuf refuses (EMSR842 transportationL). The GeoParquet keeps Z.
        geom = shapely.force_2d(shapely.from_wkb(df.pop("geometry")))
        g = gpd.GeoDataFrame(df, geometry=geom, crs="EPSG:4326")
        g = g[~g.geometry.isna() & ~g.geometry.is_empty]
        for c in g.columns:
            if c != "geometry" and str(g[c].dtype).startswith(("datetime", "date")):
                g[c] = g[c].astype("string")
        if len(g):
            yield g


def full_extent_zoom(w: float, s: float, e: float, n: float, minz: int, maxz: int) -> int:
    """The highest zoom at which the bounds fit a 1024 x 768 pixel MapLibre
    view (a world 512 px wide at zoom 0)."""
    def my(lat: float) -> float:
        lat = max(min(lat, 85.0511), -85.0511)
        return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
    dx = max(e - w, 1e-9) / 360.0
    dy = max(my(n) - my(s), 1e-9) / (2 * math.pi)
    z = math.floor(min(math.log2(1024 / 512 / dx), math.log2(768 / 512 / dy)))
    return max(minz, min(maxz, z))


def set_center(path: Path) -> tuple[float, float, int]:
    """Point the header's centre at the middle of the bounds, at the zoom
    that shows them whole. tippecanoe puts it on the busiest tile at the
    maximum zoom, a street-level first view. Only the fixed v3 header
    changes (center_zoom at byte 118, centre lon/lat as int32 1e-7 at 119
    and 123); directories and tiles do not move."""
    with path.open("r+b") as f:
        h = f.read(127)
        if h[:7] != b"PMTiles" or h[7] != 3:
            raise SystemExit(f"{path} is not a PMTiles v3 archive")
        w, s, e, n = (struct.unpack("<i", h[i:i + 4])[0] / 1e7 for i in (102, 106, 110, 114))
        z = full_extent_zoom(w, s, e, n, h[100], h[101])
        lon = (w + e) / 2
        # the middle of the Mercator y range, not the mean of the latitudes
        ys = [math.log(math.tan(math.pi / 4 + math.radians(max(min(v, 85.0511), -85.0511)) / 2))
              for v in (s, n)]
        lat = math.degrees(2 * math.atan(math.exp(sum(ys) / 2)) - math.pi / 2)
        f.seek(118)
        f.write(bytes([z]) + struct.pack("<ii", round(lon * 1e7), round(lat * 1e7)))
    return lon, lat, z


def tile(cid: str, src: Path) -> str | None:
    import geopandas as gpd
    combined = src.parent.parent.name == "combined"
    try:
        with tempfile.TemporaryDirectory(dir=src.parent) as tmp:
            inputs = []
            for i, g in enumerate(chunks(src)):
                fgb = Path(tmp) / f"{cid}-{i:04d}.fgb"
                g.to_file(fgb, driver="FlatGeobuf", engine="pyogrio")
                inputs += ["-L", f"{cid}:{fgb}"]  # one layer from every chunk
                if combined:
                    pts = g[[c for c in POINT_COLUMNS if c in g.columns]].copy()
                    pts = gpd.GeoDataFrame(pts, geometry=g.geometry.representative_point(), crs=g.crs)
                    pfgb = Path(tmp) / f"{cid}-points-{i:04d}.fgb"
                    pts.to_file(pfgb, driver="FlatGeobuf", engine="pyogrio")
                    inputs += ["-L", f"{cid}-points:{pfgb}"]
            if not inputs:
                return f"{cid}: no feature with a geometry"
            dest = src.with_suffix(".pmtiles")
            part = dest.with_suffix(".pmtiles.part.pmtiles")
            args = COMBINED_ARGS if combined else ARGS
            subprocess.run(["tippecanoe", "-o", str(part), *args, *inputs],
                           check=True, capture_output=True, text=True)
            set_center(part)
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
    ap.add_argument("--recenter", action="store_true",
                    help="only set the header centre of the existing archives; no tiling. "
                         "The size does not change, so upload them with "
                         "`tools/upload_data.py --confirm --force --suffix .pmtiles`")
    args = ap.parse_args()
    only = {c for c in args.only.split(",") if c}
    todo = targets(args.out, only)
    if args.recenter:
        for _cid, src in todo:
            set_center(src.with_suffix(".pmtiles"))
        print(f"{len(todo)} recentred; the sizes are unchanged, so upload with "
              "tools/upload_data.py --confirm --force --suffix .pmtiles")
        return 0
    with ProcessPoolExecutor(args.jobs) as pool:
        errs = [e for e in pool.map(tile, [t[0] for t in todo], [t[1] for t in todo]) if e]
    for e in errs:
        print(e)
    print(f"{len(todo) - len(errs)} of {len(todo)} tiled")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
