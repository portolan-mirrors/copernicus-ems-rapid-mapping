#!/usr/bin/env python3
"""Unit tests of tools/make_catalog.py build_combined(): which activations set
the extent and the notes of a combined collection.

Dependency-free; runs offline against a temporary manifest and catalog.

    python3 tests/test_make_catalog.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import layout  # noqa: E402
import make_catalog as mc  # noqa: E402

failures = []


def check(cond: bool, msg: str) -> None:
    print(("ok    " if cond else "FAIL  ") + msg)
    if not cond:
        failures.append(msg)


def act(code, event, activation, last):
    return {"code": code, "eventTime": event, "activationTime": activation, "lastUpdate": last,
            "name": code, "category": "Flood", "countries": ["Spain"], "aois": []}


def coll(code, layers, columns):
    return {"collection": f"{code.lower()}-analysis-extent", "activation": code,
            "family": "analysis-extent", "source_layers": layers,
            "columns": [{"name": c, "type": "double"} for c in columns],
            "source_files": [f"{code}_AOI01_DEL_PRODUCT_v1.zip"]}


with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    (t / "acts").mkdir()
    (t / "colls").mkdir()
    acts = [act("EMSR1", "2003-05-14T06:00:00", "2023-05-12T10:00:00", "2023-06-01T00:00:00"),
            act("EMSR2", "2020-01-01T00:00:00", "2020-01-02T00:00:00", "2026-12-25T00:00:00"),
            act("EMSR3", "2019-01-01T00:00:00", "2019-01-02T00:00:00", "2026-12-26T00:00:00")]
    for a in acts:
        (t / "acts" / f"{a['code']}.json").write_text(json.dumps(a))
    # EMSR1 contributes; EMSR2's collection holds no AOI layer; EMSR3 has none.
    for c in [coll("EMSR1", ["areaOfInterestA"], ["AREA_KM2"]),
              coll("EMSR2", ["imageFootprintA"], ["Area_km2"])]:
        (t / "colls" / f"{c['collection']}.json").write_text(json.dumps(c))
    layout.MANIFEST, layout.COLLECTIONS = t / "acts", t / "colls"
    mc.CATALOG = t / "catalog"
    data = t / "data"
    (data / "combined" / "areas-of-interest").mkdir(parents=True)
    (data / "combined" / "areas-of-interest" / "areas-of-interest.parquet").write_bytes(b"PAR1")
    head = bytearray(b"PMTiles\x03" + bytes(119))
    head[100], head[101], head[126] = 0, 10, 2
    (data / "combined" / "areas-of-interest" / "areas-of-interest.pmtiles").write_bytes(bytes(head))
    crec = {"collection": "areas-of-interest", "family": "analysis-extent",
            "path": "combined/areas-of-interest", "rows": 1, "bbox": [0, 0, 1, 1],
            "built": "2026-12-26T05:00:00Z", "geometry_types": ["Polygon"],
            "columns": [{"name": "AREA_KM2", "type": "double"}],
            "profiles": {"category": {"Flood": 1}}}
    doc, _ = mc.build_combined(crec, "All areas of interest", data, ("areaOfInterestA",))
    interval = doc["extent"]["temporal"]["interval"][0]
    check(interval == ["2023-05-12T10:00:00Z", "2023-06-01T00:00:00Z"],
          f"only contributing activations set the interval ({interval})")
    check(doc["ems:source_updated"] == "2023-06-01T00:00:00Z", "and ems:source_updated")
    check(doc["updated"] == crec["built"], "updated is the combined build time")
    notes = doc["processing_notes"]
    check("EMSR1 (2003-05-14)" in notes, "the implausible event time is named")
    check("Column names that differ only by case" not in notes,
          "no case note when the contributing inputs have one spelling")
    (t / "colls" / "emsr3-analysis-extent.json").write_text(json.dumps(
        coll("EMSR3", ["areaOfInterestA"], ["Area_km2"])))
    doc, _ = mc.build_combined(crec, "All areas of interest", data, ("areaOfInterestA",))
    check("`AREA_KM2` and `Area_km2`" in doc["processing_notes"],
          "the case note names the folded spellings")

# A missing package counts for a family only when its product type delivers it.
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    layout.COLLECTIONS = t
    mc._family_types.clear()
    (t / "emsr1-built-up.json").write_text(json.dumps(
        {"source_files": ["EMSR1_AOI01_GRA_PRODUCT_v1.zip"]}))
    got = mc.family_missing("built-up", ["EMSR1_AOI02_DEL_PRODUCT_v1.zip",
                                         "EMSR1_AOI03_GRA_PRODUCT_v2.zip"])
    check(got == ["EMSR1_AOI03_GRA_PRODUCT_v2.zip"],
          f"a delineation package is not missing from built-up ({got})")

# The description names the values it leaves out, in the right number.
rec = act("EMSR9", "2024-01-01T00:00:00", "2024-01-02T00:00:00", "2024-02-01T00:00:00")
base = {"family": "built-up", "source_layers": ["builtUpP"], "rows": 10,
        "source_files": ["EMSR9_AOI01_GRA_PRODUCT_v1.zip"]}
one = mc.collection_description(rec, {**base, "profiles": {"damage_gra": {
    "Damaged": 5, "Destroyed": 3, "Possibly damaged": 1, "No visible damage": 1}}})
two = mc.collection_description(rec, {**base, "profiles": {"damage_gra": {
    "Damaged": 4, "Destroyed": 2, "Possibly damaged": 2, "No visible damage": 1, "Not Analysed": 1}}})
check("and 1 more value (1 row)." in one, "one value left out reads in the singular")
check("and 2 more values (2 rows)." in two, "two values left out read in the plural")
none = mc.collection_description(rec, {**base, "profiles": {"damage_gra": {"Damaged": 10}}})
check("more value" not in none, "a complete list has no suffix")

# The analysis-extent opacity and width match only the layers a file has.
def matched(expr):
    return expr[2:-1:2] if isinstance(expr, list) and expr[0] == "match" else []


for layers, want in (({"areaOfInterestA", "imageFootprintA"}, ["areaOfInterestA", "imageFootprintA"]),
                     ({"imageFootprintA"}, ["imageFootprintA"]),
                     ({"notAnalysedA"}, [])):
    sj = mc.style_json("x", "analysis-extent", "source_layer", "t",
                       [(v, "#000000", 1) for v in sorted(layers)], layers=layers)
    paint = next(lyr for lyr in sj["layers"] if lyr["type"] == "fill")["paint"]
    width = next(lyr for lyr in sj["layers"] if lyr["id"] == "x-outline")["paint"]["line-width"]
    check(matched(paint["fill-opacity"]) == want, f"opacity matches {want} for {sorted(layers)}")
    check(matched(width) == (["areaOfInterestA"] if "areaOfInterestA" in layers else [])
          and (isinstance(width, list) or width == 0.8), f"width for {sorted(layers)}")

# The Related section names the layer filter of a combined collection.
ext = mc.related_md({"code": "EMSR9"}, {"family": "analysis-extent", "path": "flood/2024/emsr9/x",
                                         "source_layers": ["areaOfInterestA", "imageFootprintA"]})
check("`areaOfInterestA` rows" in ext and "(`imageFootprintA`) are not in it" in ext,
      "the AOI line names the combined layer filter")
obs = mc.related_md({"code": "EMSR9"}, {"family": "observed-event", "path": "flood/2024/emsr9/x",
                                         "source_layers": ["observedEventA"]})
check("selects these rows" in obs and "not in it" not in obs, "unfiltered families hold every row")

if failures:
    print(f"{len(failures)} failure(s)")
    raise SystemExit(1)
print("OK: combined metadata holds")
