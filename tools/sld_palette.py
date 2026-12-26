#!/usr/bin/env python3
"""Collect the EMS map colours from the SLD files in the product packages.

    python3 tools/sld_palette.py --work DIR

Each package ships one SLD per layer. A rule filters on one attribute value
(`<ogc:PropertyName>notation</ogc:PropertyName>` equal to `Flooded area`) and
paints it with a fill or stroke colour. This script reads every SLD under
DIR/zips/ and writes tools/palette.json: for each layer stem, attribute and
value, the colour EMS used most often, and how many SLDs used it. A rule
drawn only with an SVG pattern has no colour and is left out.

make_catalog.py builds the styles from tools/palette.json, so the catalog
uses the publisher's own colours wherever the publisher has one.
"""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "palette.json"
RULE = re.compile(r"<se:Rule>(.*?)</se:Rule>", re.S)
EQ = re.compile(r"<ogc:PropertyIsEqualTo>\s*<ogc:PropertyName>([^<]+)</ogc:PropertyName>\s*"
                r"<ogc:Literal>([^<]*)</ogc:Literal>", re.S)
COLOR = re.compile(r'<se:(Fill|Stroke)>(.*?)</se:\1>', re.S)
HEX = re.compile(r'name="(?:fill|stroke)">(#[0-9a-fA-F]{6})<')
STEM = re.compile(r"_([a-zA-Z]+?)[APL]?_v\d+\.sld$")


def rule_colour(rule: str) -> str | None:
    """The fill colour of a rule, else its last stroke colour (the line on top)."""
    fills, strokes = [], []
    for kind, body in COLOR.findall(rule):
        for c in HEX.findall(body):
            (fills if kind == "Fill" else strokes).append(c.lower())
    if fills:
        return fills[0]
    return strokes[-1] if strokes else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, type=Path)
    args = ap.parse_args()
    seen: dict = defaultdict(Counter)
    for zpath in sorted((args.work / "zips").glob("*/*.zip")):
        with zipfile.ZipFile(zpath) as z:
            for name in z.namelist():
                m = STEM.search(name)
                if not m:
                    continue
                sld = z.read(name).decode("utf-8", "replace")
                for rule in RULE.findall(sld):
                    eqs = EQ.findall(rule)
                    colour = rule_colour(rule)
                    if colour is None:
                        continue
                    for prop, value in eqs:
                        seen[(m.group(1), prop.strip(), value.strip())][colour] += 1
    out: dict = {}
    for (stem, prop, value), counts in sorted(seen.items()):
        colour, n = counts.most_common(1)[0]
        out.setdefault(stem, {}).setdefault(prop, {})[value] = {"colour": colour, "slds": n}
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"{sum(len(v) for s in out.values() for v in s.values())} values in {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
