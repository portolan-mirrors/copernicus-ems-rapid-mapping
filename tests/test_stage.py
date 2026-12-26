#!/usr/bin/env python3
"""Unit tests of tools/stage.py: merge() column types across product packages,
a shapefile without .shx, replace_records() and decimal_comma().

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

# A shapefile packaged without its .shx index (as EMSR702 AOI03 GRA MONIT01 v3).
import tempfile  # noqa: E402
import zipfile  # noqa: E402

import pyogrio  # noqa: E402
from stage import package_layers  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    src = gpd.GeoDataFrame({"obj_desc": ["a", "b", "c"]},
                           geometry=[Point(1, 2), Point(3, 4), Point(5, 6)], crs="EPSG:4326")
    shp = tmp / "EMSR999_AOI01_GRA_PRODUCT_builtUpP_v1.shp"
    pyogrio.write_dataframe(src, shp)
    zdir = tmp / "zips" / "EMSR999"
    zdir.mkdir(parents=True)
    zpath = zdir / "EMSR999_AOI01_GRA_PRODUCT_v1.zip"
    with zipfile.ZipFile(zpath, "w") as z:
        for ext in ("shp", "dbf", "prj"):
            z.write(shp.with_suffix("." + ext), "EMSR999_AOI01_GRA_PRODUCT_v1/" + shp.with_suffix("." + ext).name)
    for attempt in (1, 2):
        layers = package_layers(zpath)
        check(len(layers) == 1 and layers[0][0] == "builtUpP_v1", f"run {attempt}: the layer is found ({layers})")
        got = pyogrio.read_dataframe(layers[0][1])
        check(got["obj_desc"].tolist() == ["a", "b", "c"]
              and [(p.x, p.y) for p in got.geometry] == [(1, 2), (3, 4), (5, 6)],
              f"run {attempt}: rows, attributes and geometry are those of the source")
    check(pyogrio.get_gdal_config_option("SHAPE_RESTORE_SHX") is None,
          "SHAPE_RESTORE_SHX is unset afterwards")

# replace_records: a dropped family loses its record and local files only.
import json  # noqa: E402

from stage import decimal_comma, replace_records  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    coll, out = tmp / "collections", tmp / "publish"
    coll.mkdir()
    recs = {"emsr999-built-up": "flood/2024/emsr999/emsr999-built-up",
            "emsr999-transportation": "flood/2024/emsr999/emsr999-transportation",
            "emsr998-built-up": "flood/2024/emsr998/emsr998-built-up"}
    for cid, path in recs.items():
        (coll / f"{cid}.json").write_text(json.dumps({"collection": cid, "path": path}))
        (out / path).mkdir(parents=True)
        (out / path / f"{cid}.pmtiles").write_bytes(b"x")
    replace_records("EMSR999", [{"collection": "emsr999-built-up", "path": recs["emsr999-built-up"]}],
                    out, coll)
    check(not (out / recs["emsr999-transportation"]).exists()
          and not (coll / "emsr999-transportation.json").exists(),
          "a dropped family loses its record and its local directory")
    check((out / recs["emsr999-built-up"] / "emsr999-built-up.pmtiles").exists()
          and (coll / "emsr999-built-up.json").exists(),
          "a kept family keeps its record and its other files")
    check((out / recs["emsr998-built-up"]).exists() and (coll / "emsr998-built-up.json").exists(),
          "another activation is untouched")

# decimal_comma: text measures become numbers, real text fails.
g = decimal_comma(pd.DataFrame({"area": ["3159,401432", "12.5", None], "elev": ["300", "200", ""]}), "t")
check(g["area"].tolist()[:2] == [3159.401432, 12.5] and pd.isna(g["area"].iloc[2]),
      "decimal-comma area text reads as numbers")
check(g["elev"].tolist()[:2] == [300.0, 200.0], "elev text reads as numbers")
try:
    decimal_comma(pd.DataFrame({"area": ["Not Applicable"]}), "t")
    check(False, "non-numeric area text fails")
except RuntimeError:
    check(True, "non-numeric area text fails")

# hilbert_sort keeps rows with a null or empty geometry, last.
from shapely.geometry import Polygon  # noqa: E402

from stage import hilbert_sort  # noqa: E402

h = gpd.GeoDataFrame({"k": [1, 2, 3, 4]},
                     geometry=[Point(5, 5), None, Polygon(), Point(0, 0)], crs="EPSG:4326")
hs = hilbert_sort(h)
check(len(hs) == 4 and hs["k"].tolist()[2:] == [2, 3], "null and empty geometries are kept, last")

from stage import profile  # noqa: E402

pr = profile(pd.DataFrame({"c": ["b", "a", None, "a", "b", "c"]}), "c")
check(list(pr.items()) == [("a", 2), ("b", 2), ("<null>", 1), ("c", 1)],
      f"a profile puts most rows first and breaks ties by value ({pr})")
rows_ = ["b", "a", None, "a", "b", "c"]
cut = [profile(pd.DataFrame({"c": r}), "c", limit=1) for r in (rows_, rows_[::-1])]
check(cut == [{"a": 2}, {"a": 2}], f"the limit cuts after the tie-break, in any row order ({cut})")

if failures:
    raise SystemExit(1)
print("stage tests passed")
