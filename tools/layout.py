"""Where each activation and collection lives, and what each family holds.

catalog/<category>/[<year>/]<code>/<code>-<family>/

- <category> is the API `category` (ems.CATEGORY_DIRS).
- The categories in ems.YEAR_GROUPED, which held ems.YEAR_GROUP_MIN
  activations or more at the first build, are grouped by the year of
  `activationTime` (PORTO-CORE-078).
- <code> is the activation code in lower case, for example `emsr939`.
- A collection merges the layers of one family over every AOI and product
  of the activation. `source_layer` and `source_file` name each row's origin.
"""
from __future__ import annotations

import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

import ems

MANIFEST = ems.MANIFEST
COLLECTIONS = ems.ROOT / "manifest" / "collections"

# Layer name stems (the name without the geometry letter and `_v<n>`) by
# family. The stems are the EMS layer names; a stem not listed here goes to
# `other`, and the build report names it.
FAMILIES = {
    # Flood delineations of 2023 name the depth and extent layers waterDepth,
    # waterExtent and maximumWaterExtent; later ones floodDepth,
    # observedEvent and maximumFloodExtent. groundMovement is the
    # line-of-sight displacement of a ground movement (GRM) product.
    "observed-event": ("observedEvent", "previousObservedEvent", "maximumFloodExtent",
                       "floodDepth", "modelledEvent", "waterDepth", "waterExtent",
                       "maximumWaterExtent", "groundMovement"),
    "built-up": ("builtUp",),
    "transportation": ("transportation",),
    "facilities": ("facilities",),
    "natural-land-use": ("naturalLandUse",),
    "crisis-information": ("ancillaryCrisisInfo",),
    "hydrography": ("hydrography",),
    "physiography": ("physiography",),
    "analysis-extent": ("areaOfInterest", "imageFootprint", "notAnalysed"),
}
FAMILY_TITLES = {
    "observed-event": "observed event (hazard extent)",
    "built-up": "built-up areas and damage",
    "transportation": "transportation",
    "facilities": "facilities",
    "natural-land-use": "natural land use",
    "crisis-information": "ancillary crisis information",
    "hydrography": "hydrography",
    "physiography": "physiography",
    "analysis-extent": "analysis extent (AOI, image footprints, not analysed)",
    "other": "other layers",
}
_STEM = {stem: fam for fam, stems in FAMILIES.items() for stem in stems}

# Columns stage.py adds to every row, in this order.
ADDED = ["activation", "aoi_number", "aoi_name", "product_type", "product",
         "monitoring_number", "product_version", "source_layer", "source_file"]
# Columns whose value counts stage.py records, for styles and docs.
PROFILED = ["source_layer", "product_type", "event_type", "obj_desc", "notation", "det_method",
            "damage_gra", "obj_type", "info", "dmg_src_name", "or_src_name", "value"]
# A combined record also profiles the activation's category (its default style).
COMBINED_PROFILED = [*PROFILED, "category"]


def family_of(stem: str) -> str:
    return _STEM.get(stem, "other")


def code_dir(code: str) -> str:
    return code.lower()


def collection_id(code: str, family: str) -> str:
    return f"{code.lower()}-{family}"


@lru_cache(maxsize=None)
def category_counts() -> Counter:
    c: Counter = Counter()
    for p in MANIFEST.glob("EMSR*.json"):
        c[json.loads(p.read_text())["category"]] += 1
    return c


def category_dir(category: str) -> str:
    if category not in ems.CATEGORY_DIRS:
        raise KeyError(f"unknown EMS category {category!r}: add it to ems.CATEGORY_DIRS")
    return ems.CATEGORY_DIRS[category]


def grouped_by_year(category: str) -> bool:
    # A fixed list, so a growing category never moves published paths. A
    # category outside it that reaches YEAR_GROUP_MIN fails
    # tests/test_layout.py, and a maintainer decides.
    return category in ems.YEAR_GROUPED


def activation_dir(rec: dict) -> Path:
    cat = rec["category"]
    parts = [category_dir(cat)]
    if grouped_by_year(cat):
        parts.append(rec["activationTime"][:4])
    parts.append(code_dir(rec["code"]))
    return Path(*parts)


def collection_dir(rec: dict, family: str) -> Path:
    return activation_dir(rec) / collection_id(rec["code"], family)


def delivered(rec: dict):
    """(aoi, product) for each product with a downloadable package."""
    for a in rec["aois"]:
        for p in a["products"]:
            if p["downloadPath"] and (p.get("version") or {}).get("statusCode") == "F":
                yield a, p
