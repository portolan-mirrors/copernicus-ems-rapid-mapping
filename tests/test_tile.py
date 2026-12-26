#!/usr/bin/env python3
"""Unit test of tools/tile.py chunks(): a layer that mixes 2D and 3D
coordinates, with a null geometry, streams across a batch boundary into
FlatGeobuf inputs. No tippecanoe is needed.

Skips (exit 0) when geopandas or pyogrio is not installed, as in the light CI
job.

    python3 tests/test_tile.py
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import importlib.util  # noqa: E402

try:
    if importlib.util.find_spec("pyogrio") is None:  # the FlatGeobuf writer
        raise ImportError("pyogrio")
    import geopandas as gpd
    from shapely.geometry import LineString
except ImportError:
    print("skip  geopandas or pyogrio is not installed")
    raise SystemExit(0)

from tile import chunks  # noqa: E402

failures = []


def check(cond: bool, msg: str) -> None:
    print(("ok    " if cond else "FAIL  ") + msg)
    if not cond:
        failures.append(msg)


with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "mixed.parquet"
    g = gpd.GeoDataFrame(
        {"obj_type": ["a", "b", "c"]},
        geometry=[LineString([(0, 0), (1, 1)]), LineString([(0, 0, 5), (1, 1, 6)]), None],
        crs="EPSG:4326")
    g.to_parquet(src)
    out = list(chunks(src, batch_rows=2))
    rows = sum(len(c) for c in out)
    check(rows == 2, f"two drawable rows remain ({rows})")
    check(all(not c.geometry.has_z.any() for c in out), "no tile geometry has Z")
    try:
        for i, c in enumerate(out):
            c.to_file(Path(tmp) / f"c{i}.fgb", driver="FlatGeobuf", engine="pyogrio")
        check(True, "every chunk writes to FlatGeobuf")
    except Exception as exc:  # the regression this test guards
        check(False, f"every chunk writes to FlatGeobuf ({exc!r})")
    back = gpd.read_parquet(src)
    check(bool(back.geometry.has_z.iloc[1]), "the GeoParquet keeps its Z values")

# The header centre opens on the whole extent, not on the busiest z14 tile.
import math  # noqa: E402
import struct  # noqa: E402

from tile import full_extent_zoom, set_center  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    pm = Path(tmp) / "a.pmtiles"
    head = bytearray(b"PMTiles\x03" + bytes(119))
    head[100], head[101] = 0, 14
    head[102:118] = struct.pack("<iiii", int(-1.0e7), int(39.0e7), int(-0.2e7), int(39.6e7))
    head[118:127] = bytes([14]) + struct.pack("<ii", int(-0.5e7), int(39.4e7))
    pm.write_bytes(bytes(head) + b"tiles")
    lon, lat, z = set_center(pm)
    h = pm.read_bytes()
    check(h[118] == z, "the header holds the new zoom")
    # independent check: the bounds fit 1024 x 768 MapLibre pixels at z, not at z + 1
    def px(z, lo, hi, lat=False):
        f = (lambda v: math.log(math.tan(math.pi / 4 + math.radians(v) / 2))) if lat else (lambda v: math.radians(v))
        return 512 * 2 ** z * (f(hi) - f(lo)) / (2 * math.pi)
    fits = lambda z: px(z, -1.0, -0.2) <= 1024 and px(z, 39.0, 39.6, True) <= 768
    check(fits(z) and not fits(z + 1), f"centre zoom shows the bounds whole ({z})")
    check(abs(struct.unpack("<i", h[119:123])[0] / 1e7 + 0.6) < 1e-6, "centre longitude is the middle")
    check(h[127:] == b"tiles" and h[:118] == bytes(head[:118]), "only the centre bytes change")
check(full_extent_zoom(-180, -60, 180, 80, 0, 10) == 1, "a world extent opens at zoom 1 (1024 px wide)")
check(full_extent_zoom(-100.1, -40, 168.8, 60, 0, 10) == 1, "a 269-degree extent opens at zoom 1 (765 px wide)")

if failures:
    print(f"{len(failures)} failure(s)")
    raise SystemExit(1)
print("OK: tile chunks hold")
