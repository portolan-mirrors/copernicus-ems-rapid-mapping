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

if failures:
    print(f"{len(failures)} failure(s)")
    raise SystemExit(1)
print("OK: tile chunks hold")
