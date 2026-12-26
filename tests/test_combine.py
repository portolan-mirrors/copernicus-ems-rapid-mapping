#!/usr/bin/env python3
"""Unit tests of tools/combine.py: the streamed incremental rewrite and the
DuckDB statistics of a combined file.

Skips (exit 0) when geopandas or duckdb is not installed, as in the light CI
job.

    python3 tests/test_combine.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import importlib.util  # noqa: E402

try:
    if importlib.util.find_spec("duckdb") is None:  # stats() needs it
        raise ImportError("duckdb")
    import geopandas as gpd
    import pandas as pd
    import pyarrow.parquet as pq
    from shapely.geometry import Point
except ImportError:
    print("skip  geopandas or duckdb is not installed")
    raise SystemExit(0)

from combine import fold_case, stats, stream_incremental, write  # noqa: E402

failures = []


def check(cond: bool, msg: str) -> None:
    print(("ok    " if cond else "FAIL  ") + msg)
    if not cond:
        failures.append(msg)


def rows(act: str, n: int, x0: float, **extra) -> gpd.GeoDataFrame:
    t = pd.Timestamp("2024-05-01T00:00:00Z")
    return gpd.GeoDataFrame({
        "activation": [act] * n, "source_layer": ["builtUpP"] * n,
        "damage_gra": ["Destroyed"] * n,
        "activation_time": pd.Series([t] * n, dtype="datetime64[ns, UTC]"), **extra},
        geometry=[Point(x0 + i, 1) for i in range(n)], crs="EPSG:4326")


with tempfile.TemporaryDirectory() as tmp:
    dest = Path(tmp) / "c.parquet"
    write(pd.concat([rows("EMSR1", 3, 0, code=[1, 2, 3]), rows("EMSR2", 2, 10, code=[4, 5])],
                    ignore_index=True), dest)
    new = pd.DataFrame(rows("EMSR2", 4, 20, code=["x", "y", "z", "w"], extra_col=[1.5] * 4))
    n = stream_incremental(dest, {"EMSR2"}, [new])
    t = pq.read_table(dest)
    check(n == 7 and t.num_rows == 7, f"the kept rows and the new rows are written ({n})")
    acts = t["activation"].to_pylist()
    check(acts == ["EMSR1"] * 3 + ["EMSR2"] * 4, "the old rows of a replaced activation are gone, new rows follow")
    check(str(t.schema.field("code").type) == "large_string"
          and t["code"].to_pylist() == ["1", "2", "3", "x", "y", "z", "w"],
          "a column that is a number on one side and text on the other becomes text")
    check(t["extra_col"].to_pylist()[:3] == [None] * 3, "a new column is null in the kept rows")
    geo = json.loads(pq.read_schema(dest).metadata[b"geo"])["columns"]["geometry"]
    check(geo["bbox"][2] >= 23 and "covering" in geo, "the GeoParquet bbox takes in the new rows; covering kept")
    st = stats(dest)
    check(st["rows"] == 7 and st["activations"] == 2 and st["geometry_types"] == ["Point"],
          f"stats count rows, activations and geometry types ({st['rows']}, {st['geometry_types']})")
    check(st["profiles"]["damage_gra"] == {"Destroyed": 7}, "stats profile a column")
    check(st["bbox"][0] == 0 and st["bbox"][2] == 23, f"stats bbox from the bbox column ({st['bbox']})")
    # A withdrawal: no new rows.
    n = stream_incremental(dest, {"EMSR1"}, [])
    check(n == 4 and pq.read_table(dest)["activation"].to_pylist() == ["EMSR2"] * 4,
          "an activation with no new rows is only removed")

    # The guard: a wrong expected count leaves the current file in place.
    before = dest.read_bytes()
    try:
        stream_incremental(dest, {"EMSR2"}, [new], expect_new=99)
        check(False, "a row count that does not add up stops the rewrite")
    except SystemExit:
        check(dest.read_bytes() == before and not dest.with_suffix(".parquet.tmp").exists(),
              "a row count that does not add up stops the rewrite and keeps the current file")

# Names that differ only by case become one column.
a = pd.DataFrame({"activation": ["E1"], "Shape_Area": [1.0]})
b = pd.DataFrame({"activation": ["E2"], "SHAPE_Area": [2.0]})
both = pd.DataFrame({"activation": ["E3"], "SHAPE_Area": [None], "shape_area": [3.0]})
fa, fb, fc = fold_case([a, b, both])
check(list(fb.columns) == ["activation", "Shape_Area"] and fb["Shape_Area"].tolist() == [2.0],
      "a second spelling takes the first spelling met")
check(list(fc.columns) == ["activation", "Shape_Area"] and fc["Shape_Area"].tolist() == [3.0],
      "a frame with two spellings keeps one column with the non-null value")
(fd,) = fold_case([a], current=["activation", "SHAPE_Area"])
check(list(fd.columns) == ["activation", "SHAPE_Area"], "the spelling of the current file wins")

# An incremental rewrite of a file that holds both spellings makes one column.
with tempfile.TemporaryDirectory() as tmp:
    dest = Path(tmp) / "c.parquet"
    write(pd.concat([rows("EMSR1", 2, 0, Shape_Area=[1.0, 2.0]),
                     rows("EMSR2", 2, 10, SHAPE_Area=[3.0, 4.0]),
                     rows("EMSR3", 1, 20, Shape_Area=[9.0])], ignore_index=True), dest)
    new = pd.DataFrame(rows("EMSR3", 1, 30, SHAPE_Area=[5.0]))
    n = stream_incremental(dest, {"EMSR3"}, fold_case([new], pq.read_schema(dest).names))
    t = pq.read_table(dest)
    names = [c for c in t.column_names if c.lower() == "shape_area"]
    vals = sorted(t["Shape_Area"].to_pylist()) if names == ["Shape_Area"] else None
    check(n == 5 and names == ["Shape_Area"] and vals == [1.0, 2.0, 3.0, 4.0, 5.0],
          f"an incremental rewrite folds both spellings of the current file ({names}, {vals})")

if failures:
    raise SystemExit(1)
print("combine tests passed")
