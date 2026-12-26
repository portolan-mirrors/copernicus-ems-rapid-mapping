#!/usr/bin/env python3
"""Layout, item-mirror and style gates for every collection.

1. Every activation with a staged collection is reachable from the root
   through its category (and year) subcatalog, and every collection record
   in manifest/ has its collection.json at the path layout.py gives.
2. Each collection holds one GeoParquet file, so it exposes it as a
   collection-level `data` asset with no items (PORTO-CORE-017, rashid
   PTL-COL-001), and is exempt from the items.parquet rule. A collection that
   gains item links MUST also publish an `items.parquet` stac-geoparquet
   mirror with role `collection-mirror` (PORTO-FMT-040, PORTO-FMT-041); the
   test fails if one is missing.
3. Each collection has one PMTiles link and one PMTiles asset with the
   `visual` role and the same layers (PORTO-FMT-011, the browser draws only
   assets), exactly one default style, and a thumbnail asset.
4. Every `match` value of a default style occurs in its column, as
   tools/stage.py measured it (the legend rule).
5. A category that is not grouped by year holds fewer than
   ems.YEAR_GROUP_MIN activations (PORTO-CORE-078); otherwise a maintainer
   adds it to ems.YEAR_GROUPED.

    python3 tests/test_layout.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import ems  # noqa: E402
import layout  # noqa: E402

CATALOG = ROOT / "catalog"
failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)
    print(f"FAIL  {msg}")


def children(path: Path) -> list[Path]:
    doc = json.loads(path.read_text())
    return [(path.parent / link["href"]).resolve() for link in doc["links"] if link["rel"] == "child"]


# 1. Reachability.
reached: set[Path] = set()
todo = [(CATALOG / "catalog.json").resolve()]
while todo:
    p = todo.pop()
    if p in reached:
        continue
    reached.add(p)
    if not p.exists():
        fail(f"{p.relative_to(ROOT)}: linked as a child but missing")
        continue
    if p.name == "catalog.json":
        todo += children(p)

records = [json.loads(p.read_text()) for p in sorted(layout.COLLECTIONS.glob("*.json"))]
records += [json.loads(p.read_text()) for p in sorted((ROOT / "manifest" / "combined").glob("*.json"))]
for r in records:
    path = (CATALOG / r["path"] / "collection.json").resolve()
    if path not in reached:
        fail(f"{r['collection']}: {path.relative_to(ROOT)} is not reachable from the root")
    # Every record comes from the current stage.py / combine.py: each
    # profiled column it lists has a profile, and no two column names differ
    # only by case (DuckDB could not tell them apart).
    names = [c["name"] for c in r["columns"]]
    profiled = layout.COMBINED_PROFILED if r["path"].startswith("combined/") else layout.PROFILED
    missing = [c for c in profiled if c in names and c not in r.get("profiles", {})]
    if missing:
        fail(f"{r['collection']}: no profile of {missing}; stage it again")
    folded = [n.lower() for n in names]
    if len(set(folded)) != len(folded):
        fail(f"{r['collection']}: column names differ only by case; combine it again")
for p in CATALOG.rglob("collection.json"):
    if p.resolve() not in reached:
        fail(f"{p.relative_to(ROOT)}: orphan collection")

by_path = {(CATALOG / r["path"] / "collection.json").resolve(): r for r in records}
n = 0
for path in sorted(p for p in reached if p.name == "collection.json" and p.exists()):
    coll = json.loads(path.read_text())
    cid = coll["id"]
    rec = by_path.get(path)
    if rec is None:
        fail(f"{cid}: no record in manifest/")
        continue
    if cid != rec["collection"] or path.parent.name != cid:
        fail(f"{cid}: id, directory and record disagree")
    assets = coll["assets"]
    # 2. Single-file layout, or items with a mirror.
    items = [link for link in coll["links"] if link["rel"] == "item"]
    data = [k for k, a in assets.items() if "data" in a.get("roles", [])]
    if items:
        mirror = [a for a in assets.values() if "collection-mirror" in a.get("roles", [])
                  and a["href"].endswith("items.parquet")]
        if not mirror:
            fail(f"{cid}: has {len(items)} items but no items.parquet collection-mirror asset")
    elif data != ["data"]:
        fail(f"{cid}: a single-file collection needs exactly one collection-level data asset, has {data}")
    for sub in path.parent.iterdir():
        if sub.is_dir() and sub.name not in ("styles", "versions"):
            fail(f"{cid}: unexpected directory {sub.name} (an item directory needs items.parquet)")
    if assets["data"].get("table:row_count") != rec["rows"]:
        fail(f"{cid}: table:row_count {assets['data'].get('table:row_count')} != staged {rec['rows']}")
    # 3. PMTiles link and asset, styles, thumbnail.
    pm_links = [link for link in coll["links"] if link["rel"] == "pmtiles"]
    pm_assets = [a for a in assets.values() if a.get("type") == "application/vnd.pmtiles"]
    if len(pm_links) != 1 or len(pm_assets) != 1:
        fail(f"{cid}: needs one pmtiles link and one pmtiles asset")
    else:
        if "visual" not in pm_assets[0]["roles"]:
            fail(f"{cid}: the PMTiles asset lacks the visual role")
        if pm_links[0].get("pmtiles:layers") != pm_assets[0].get("pmtiles:layers") \
                or cid not in pm_links[0].get("pmtiles:layers", []):
            fail(f"{cid}: pmtiles:layers of the link and the asset differ")
    defaults = [a for a in assets.values() if {"style", "default"} <= set(a.get("roles", []))]
    if len(defaults) != 1:
        fail(f"{cid}: {len(defaults)} default styles")
        continue
    if "thumbnail" not in assets:
        fail(f"{cid}: no thumbnail asset")
    # 4. Legend rule.
    for key, a in assets.items():
        if "style" not in a.get("roles", []):
            continue
        style = json.loads((path.parent / a["href"]).read_text())
        # Every `match` on a property in any paint value (colour, opacity,
        # width); a match may fall back to a second match on another column.
        for lyr in style["layers"]:
            for prop, expr in (lyr.get("paint") or {}).items():
                while isinstance(expr, list) and expr and expr[0] == "match" \
                        and isinstance(expr[1], list) and expr[1][0] == "get":
                    col = expr[1][1]
                    present = set(rec["profiles"].get(col)
                                  or (rec["source_layers"] if col == "source_layer" else {}))
                    for value in expr[2:-1:2]:
                        if value not in present:
                            fail(f"{cid}/{key}: {lyr['id']} {prop} lists {value!r}, "
                                 f"which `{col}` does not hold")
                    expr = expr[-1]
    n += 1

# 5. Year grouping.
counts = Counter(json.loads(p.read_text())["category"] for p in layout.MANIFEST.glob("EMSR*.json"))
for cat, c in counts.items():
    if cat not in ems.YEAR_GROUPED and c >= ems.YEAR_GROUP_MIN:
        fail(f"category {cat!r} has {c} activations and is not grouped by year: add it to "
             f"ems.YEAR_GROUPED (this moves its published paths)")

if failures:
    raise SystemExit(1)
print(f"layout, item-mirror and style gates passed for {n} collections")
