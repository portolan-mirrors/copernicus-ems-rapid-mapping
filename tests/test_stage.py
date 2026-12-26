#!/usr/bin/env python3
"""Unit tests of tools/stage.py merge(): column types across product packages.

pyogrio reads an integer column with a null as float64, so one package can
give `dmg_src_id` as int64 and the next as float64. The merge must keep the
ids numeric and equal, keep datetimes in UTC, and turn a column to text only
when it mixes text with numbers.

Skips (exit 0) when geopandas is not installed, as in the light CI job.

    python3 tests/test_stage.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

try:
    import geopandas as gpd
    import pandas as pd
    from shapely.geometry import Point
except ImportError:
    print("skip  geopandas is not installed")
    raise SystemExit(0)

from stage import merge  # noqa: E402

failures = []


def check(cond: bool, msg: str) -> None:
    print(("ok    " if cond else "FAIL  ") + msg)
    if not cond:
        failures.append(msg)


def frame(**cols) -> pd.DataFrame:
    n = len(next(iter(cols.values())))
    return pd.DataFrame(gpd.GeoDataFrame(cols, geometry=[Point(0, 0)] * n, crs="EPSG:4326"))


a = frame(dmg_src_id=pd.Series([16, 17], dtype="int64"), area=[1.5, 2.0],
          when=pd.to_datetime(["2024-01-01T00:00:00Z", "2024-01-02T00:00:00Z"]),
          code=["5-Flood", "5-Flood"], mixed=[1.0, 2.0])
b = frame(dmg_src_id=pd.Series([16.0, None], dtype="float64"), area=pd.Series([3, 4], dtype="int64"),
          when=pd.to_datetime(["2024-01-03"]).append(pd.DatetimeIndex([pd.NaT])),
          code=["8-Wildfire", None], mixed=["Not Applicable", "x"])
g = merge([a, b])

check(str(g["dmg_src_id"].dtype) == "Int64", f"int + float-with-null ids merge to Int64 ({g['dmg_src_id'].dtype})")
check(g["dmg_src_id"].tolist()[:3] == [16, 17, 16], "the ids keep their values")
check(g["dmg_src_id"].isna().sum() == 1, "the null id stays null")
check(str(g["area"].dtype) == "float64", f"float + int areas merge to float64 ({g['area'].dtype})")
check(str(g["when"].dt.tz) == "UTC", "naive and UTC datetimes merge in UTC")
check(g["mixed"].tolist() == ["1", "2", "Not Applicable", "x"],
      "a column mixing numbers and text becomes text, integral floats without .0")
check(g["code"].tolist()[:3] == ["5-Flood", "5-Flood", "8-Wildfire"], "text stays text")
check(len(g) == 4 and g.crs.to_epsg() == 4326, "rows and CRS are kept")

f1 = frame(area=[1.0, 2.0])
f2 = frame(area=[3.0, 4.0])
check(str(merge([f1, f2])["area"].dtype) == "float64", "two float frames of whole numbers stay float64")

if failures:
    raise SystemExit(1)
print("merge type tests passed")
