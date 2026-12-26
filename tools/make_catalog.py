#!/usr/bin/env python3
"""Generate the STAC metadata, styles, READMEs and per-collection agent guides.

    python3 tools/make_catalog.py [--data-dir ../copernicus-ems-rapid-mapping-work/publish]

Inputs, all in git: manifest/activations/*.json (tools/fetch.py),
manifest/collections/*.json (tools/stage.py), manifest/combined/*.json
(tools/combine.py), tools/palette.json (tools/sld_palette.py) and
tools/schema.py.

Writes catalog/catalog.json and every catalog, collection.json, README.md and
styles/*.json below it, and the AGENTS.md of each activation collection. The
hand-written guides (catalog/AGENTS.md, catalog/README.md,
catalog/combined/AGENTS.md) are never touched.

file:size and file:checksum of the GeoParquet, PMTiles and thumbnail come
from --data-dir when the file is there; otherwise the values already in
collection.json are kept, so metadata can be regenerated without the data.
A directory under catalog/ that no record produces is removed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ems  # noqa: E402
import layout  # noqa: E402
import schema  # noqa: E402
from combine import COMBINED  # noqa: E402

ROOT = ems.ROOT
CATALOG = ROOT / "catalog"
PALETTE = ROOT / "tools" / "palette.json"
COMBINED_RECORDS = ROOT / "manifest" / "combined"
BROWSER = f"https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/{ems.SLUG}"
ROOT_TITLE = "Copernicus EMS Rapid Mapping products (Portolan mirror)"
HAND_WRITTEN = {CATALOG / "AGENTS.md", CATALOG / "README.md", CATALOG / "combined" / "AGENTS.md"}
EXTENSIONS = [
    "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json",
    "https://stac-extensions.github.io/file/v2.1.0/schema.json",
    "https://stac-extensions.github.io/table/v1.2.0/schema.json",
    "https://stac-extensions.github.io/web-map-links/v1.3.0/schema.json",
]
CAT_EXT = ["https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json"]
NO_DATA = "#9e9e9e"
# Colours for values the EMS SLDs give none for: a qualitative set.
FALLBACK = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2",
            "#17becf", "#bcbd22", "#7f7f7f", "#393b79", "#637939", "#8c6d31", "#843c39"]
CATEGORY_COLOURS = {
    "Flood": "#00c5ff", "Wildfire": "#ff3500", "Storm": "#7b3294", "Earthquake": "#8c510a",
    "Mass movement": "#ffaa00", "Volcanic activity": "#b2182b", "Industrial accident": "#4d4d4d",
    "Transport accident": "#35978f", "Humanitarian": "#1a9850", "Other": "#878787",
}
# The column each family's default style classes on, and its stated reading.
STYLE_COLUMN = {
    "observed-event": ("notation", "What each observed-event feature shows (`notation`)"),
    "built-up": ("damage_gra", "Damage grading (`damage_gra`)"),
    "transportation": ("damage_gra", "Damage grading (`damage_gra`)"),
    "facilities": ("damage_gra", "Damage grading (`damage_gra`)"),
    "natural-land-use": ("damage_gra", "Damage or burn severity (`damage_gra`)"),
    "crisis-information": ("obj_desc", "Crisis information type (`obj_desc`)"),
    "analysis-extent": ("source_layer", "Analysis extent layer (`source_layer`)"),
    "hydrography": ("source_layer", "Layer (`source_layer`)"),
    "physiography": ("source_layer", "Layer (`source_layer`)"),
    "other": ("source_layer", "Layer (`source_layer`)"),
}
LAYER_TITLES = {
    "areaOfInterestA": "Area of interest", "imageFootprintA": "Image footprint",
    "notAnalysedA": "Not analysed",
}


# ------------------------------------------------------------------ helpers

def multihash(data: bytes) -> str:
    return "1220" + hashlib.sha256(data).hexdigest()


def file_multihash(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def dump(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(obj, indent=1, ensure_ascii=False) + "\n"
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


def link(rel: str, href: str, typ: str, title: str, **extra) -> dict:
    return {"rel": rel, "href": href, "type": typ, "title": title, **extra}


def up(n: int) -> str:
    return "../" * n


def nav_links() -> list[dict]:
    return [
        link("vcs", ems.REPO, "text/html", "Source repository"),
        link("issues", f"{ems.REPO}/issues", "text/html", "Issue tracker"),
        link("about", ems.HOSTING, "text/html", "Hosting page on Source Cooperative"),
    ]


def licence_links() -> list[dict]:
    return [
        link("license", ems.CITATION_PAGE, "text/html",
             "Copernicus EMS citation guidelines: full, open and free-of-charge access, and the "
             "credit line to use"),
        link("license", ems.REG_1159, "text/html",
             "Commission Delegated Regulation (EU) No 1159/2013 (Copernicus data and information "
             "policy)"),
    ]


def pmtiles_header(path: Path) -> dict:
    """Zooms and centre from a PMTiles v3 header."""
    with open(path, "rb") as f:
        h = f.read(127)
    if h[:7] != b"PMTiles" or h[7] != 3:
        raise SystemExit(f"{path}: not a PMTiles v3 archive")
    minz, maxz = h[100], h[101]
    cz = h[118]
    clon, clat = struct.unpack("<ii", h[119:127])
    return {"pmtiles:min_zoom": minz, "pmtiles:max_zoom": maxz, "pmtiles:tile_type": "mvt",
            "pmtiles:center": [round(clon / 1e7, 6), round(clat / 1e7, 6), cz]}


def file_fields(old: dict | None, key: str, path: Path | None) -> dict:
    if path is not None and path.exists():
        return {"file:size": path.stat().st_size, "file:checksum": file_multihash(path)}
    if old and key in old.get("assets", {}) and "file:size" in old["assets"][key]:
        a = old["assets"][key]
        return {"file:size": a["file:size"], "file:checksum": a["file:checksum"]}
    raise SystemExit(f"no size and checksum for {key}: pass --data-dir with the built files")


def iso(t: str | None) -> str | None:
    if not t:
        return None
    t = t.split(".")[0]
    return t if t.endswith("Z") else t + "Z"


# An eventTime more than this before activationTime is taken as a typo of
# the source (EMSR661: 2003-05-14 for cyclone Mocha, activated 2023-05-12).
# The largest real gap in the API is 64 days (EMSR663).
EVENT_SLACK = dt.timedelta(days=366)


def event_time(rec: dict) -> str | None:
    """The eventTime of REC, or None when it is missing or implausible."""
    ev, act = rec.get("eventTime"), rec["activationTime"]
    if not ev:
        return None
    parse = lambda t: dt.datetime.fromisoformat(t.replace("Z", "")[:19])  # noqa: E731
    return ev if parse(act) - parse(ev) <= EVENT_SLACK else None


def event_note(rec: dict) -> str:
    """A sentence on an eventTime the extents do not use; else empty."""
    if rec.get("eventTime") and event_time(rec) is None:
        return (f" The API gives the event time {rec['eventTime'][:16].replace('T', ' ')} UTC, more "
                f"than a year before the activation; the temporal extent starts at the activation "
                f"time instead. The `event_time` column of the combined collections keeps the "
                f"delivered value.")
    return ""


def year(rec: dict) -> int:
    return int(rec["activationTime"][:4])


def credit_activation(rec: dict) -> str:
    return ems.CREDIT_ACTIVATION.format(year=year(rec), code=rec["code"])


def md_escape(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def md_value(v: str) -> str:
    """A delivered value as a code span, whitespace kept; leading or trailing
    whitespace is named (a no-break space is U+00A0), because a code span
    hides it."""
    body = v.replace("|", "\\|").replace("\n", "\\n")

    def name(ch: str) -> str:
        return "a space" if ch == " " else f"U+{ord(ch):04X}"
    mark = f" (ends with {name(v[-1])})" if v and v != v.rstrip() else ""
    mark += f" (starts with {name(v[0])})" if v and v != v.lstrip() else ""
    return f"`{body}`{mark}"


# ------------------------------------------------------------------ styles

_palette: dict | None = None


def palette() -> dict:
    global _palette
    if _palette is None:
        _palette = json.loads(PALETTE.read_text()) if PALETTE.exists() else {}
    return _palette


def colour_for(family: str, column: str, value: str, i: int) -> str:
    if column == "category":
        return CATEGORY_COLOURS.get(value, FALLBACK[i % len(FALLBACK)])
    for stem in layout.FAMILIES.get(family, ()):
        hit = palette().get(stem, {}).get(column, {}).get(value)
        if hit:
            return hit["colour"]
    if column == "damage_gra":
        for stem in ("facilities", "builtUp", "naturalLandUse"):
            hit = palette().get(stem, {}).get("damage_gra", {}).get(value)
            if hit:
                return hit["colour"]
    if column == "source_layer":
        fixed = {"areaOfInterestA": "#000000", "imageFootprintA": "#2b8cbe",
                 "notAnalysedA": "#bdbdbd"}
        if value in fixed:
            return fixed[value]
    return FALLBACK[i % len(FALLBACK)]


def style_classes(family: str, column: str, prof: dict) -> list[tuple[str, str, int]]:
    """(value, colour, rows) for every populated value, most rows first."""
    out = []
    for i, (value, n) in enumerate(prof.items()):
        if value == "<null>":
            continue
        out.append((value, colour_for(family, column, value, i), n))
    return out


def match_expr(column: str, classes, fallback):
    expr = ["match", ["get", column]]
    for value, c, _n in classes:
        expr += [value, c]
    return expr + [fallback] if len(expr) > 2 else fallback


def style_json(cid: str, family: str, column: str, title: str, classes, depth: int = 1,
               second: tuple[str, list] | None = None,
               layers: set[str] | None = None) -> dict:
    """A MapLibre style; depth 1 is a style in <collection>/styles/.

    `second` (column, classes) colours the features that the first column
    leaves unmatched, for example the depth class (`value`) of flood depth
    rows, which have no `notation`. `layers`, the `source_layer` values of
    the file, limits the analysis-extent opacity and width matches to them.
    """
    fallback = match_expr(second[0], second[1], NO_DATA) if second else NO_DATA
    colour = match_expr(column, classes, fallback)
    src = {"type": "vector", "url": f"pmtiles://{'../' * depth}{cid}.pmtiles",
           "attribution": "Copernicus Emergency Management Service (© European Union)"}
    poly = ["==", ["geometry-type"], "Polygon"]
    line = ["==", ["geometry-type"], "LineString"]
    point = ["==", ["geometry-type"], "Point"]
    extent = family == "analysis-extent"
    combined = depth == 1 and cid in COMBINED
    if extent:
        # match only the layers this file has, so no legend label is absent
        present = layers
        stops = [(v, o) for v, o in (("areaOfInterestA", 0.0), ("imageFootprintA", 0.04))
                 if present is None or v in present]
        opacity = (["match", ["get", "source_layer"], *[x for st in stops for x in st], 0.45]
                   if stops else 0.45)
        width = (["match", ["get", "source_layer"], "areaOfInterestA", 2.5, 0.8]
                 if present is None or "areaOfInterestA" in present else 0.8)
        outline = colour
    else:
        opacity = 0.7
        width = ["interpolate", ["linear"], ["zoom"], 4, 1.6, 10, 0.8, 15, 0.4]
        outline = colour
    layers = [
        {"id": f"{cid}-fill", "type": "fill", "source": cid, "source-layer": cid, "filter": poly,
         "paint": {"fill-color": colour, "fill-opacity": opacity}},
        {"id": f"{cid}-outline", "type": "line", "source": cid, "source-layer": cid, "filter": poly,
         "paint": {"line-color": outline, "line-width": width}},
        {"id": f"{cid}-line", "type": "line", "source": cid, "source-layer": cid, "filter": line,
         "paint": {"line-color": colour,
                   "line-width": ["interpolate", ["linear"], ["zoom"], 6, 1.5, 14, 3.5]}},
        {"id": f"{cid}-point", "type": "circle", "source": cid, "source-layer": cid,
         "filter": point,
         "paint": {"circle-color": colour,
                   "circle-radius": ["interpolate", ["linear"], ["zoom"], 2, 2.5, 10, 4, 16, 7],
                   "circle-stroke-color": "rgba(40,40,40,0.7)", "circle-stroke-width": 0.6}},
    ]
    if combined:
        # Below zoom 7 a combined collection draws one point per feature (the
        # `<id>-points` tile layer), so small polygons stay visible on a world map.
        for lyr in layers:
            lyr["minzoom"] = 7
        layers.append({"id": f"{cid}-points", "type": "circle", "source": cid,
                       "source-layer": f"{cid}-points", "maxzoom": 7,
                       "paint": {"circle-color": colour,
                                 "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 2, 7, 4],
                                 "circle-stroke-color": "rgba(40,40,40,0.6)",
                                 "circle-stroke-width": 0.4}})
    return {"version": 8, "name": title,
            "metadata": {"portolan:collection": cid,
                         "description": f"{title}. Colours from the EMS map SLDs where EMS gives "
                                        f"one (tools/palette.json)."},
            "sources": {cid: src}, "layers": layers}


# ------------------------------------------------------------------ text

def countries_text(rec: dict) -> str:
    return ", ".join(rec["countries"]) or "no country given"


def products_table(rec: dict, missing: set[str] = frozenset()) -> str:
    rows = ["| AOI | Product | Type | Status | Version | Delivered | Package |",
            "|---|---|---|---|---|---|---|"]
    for a in rec["aois"]:
        for p in a["products"]:
            v = p.get("version") or {}
            mon = f"monitoring {p['monitoringNumber']}" if p.get("monitoring") else "first product"
            status = {"F": "finished", "N": "not produced", "W": "waiting for data",
                      "I": "in production"}.get(v.get("statusCode"), v.get("statusCode") or "")
            if v.get("statusCode") == "N" and v.get("reason"):
                status += f": {md_escape(v['reason'])}"
            pkg = p["downloadPath"].rsplit("/", 1)[-1] if p.get("downloadPath") else ""
            if pkg in missing:
                status += " (not mirrored: download error)"
            rows.append(f"| {a['number']:02d} {md_escape(a['name'])} | {mon} | "
                        f"{ems.PRODUCT_TYPES.get(p['type'], p['type'])} | {status} | "
                        f"{v.get('number') or ''} | {(v.get('deliveryTime') or '')[:16]} | "
                        f"{('`' + pkg + '`') if pkg else ''} |")
    return "\n".join(rows)


def activation_description(rec: dict, n_coll: int, missing: list[str] = ()) -> str:
    sub = f" ({rec['subCategory']})" if rec.get("subCategory") else ""
    parts = [
        f"Copernicus EMS Rapid Mapping activation [{rec['code']}]"
        f"({ems.ACTIVATION_PAGE.format(code=rec['code'])}): {rec['name']}. "
        f"Category {rec['category']}{sub}, {countries_text(rec)}. Event "
        f"{(rec.get('eventTime') or '')[:16].replace('T', ' ')} UTC, activated "
        f"{rec['activationTime'][:16].replace('T', ' ')} UTC by {rec.get('activator') or 'not stated'}."
    ]
    if event_note(rec):
        parts[0] += event_note(rec)
    if rec.get("reason"):
        parts.append(f"EMS: \"{rec['reason'].strip()}\"")
    if n_coll:
        gap = ("" if not missing else
               " The backend answered an error for these packages, so their layers are not "
               "mirrored: " + ", ".join(f"`{m}`" for m in missing) + ".")
        parts.append(f"The vector layers of every delivered product, one collection per layer "
                     f"family.{gap} Credit: {credit_activation(rec)}.")
    else:
        parts.append("No product of this activation has a vector package yet.")
    return "\n\n".join(parts)


def collection_title(rec: dict, family: str) -> str:
    return f"{rec['code']} {rec['name']}: {layout.FAMILY_TITLES[family]}"


def collection_description(rec: dict, crec: dict) -> str:
    fam = crec["family"]
    layers = ", ".join(f"`{k}`" for k in crec["source_layers"])
    nums = sorted({int(m.group(1)) for f in crec["source_files"]
                   for m in [re.search(r"_AOI(\d+)_", f)] if m})
    names = {a["number"]: a["name"] for a in rec.get("aois", [])}
    aois = ", ".join(f"{n:02d} {names[n]}" if n in names else f"{n:02d}" for n in nums)
    col = STYLE_COLUMN.get(fam, ("source_layer",))[0]
    prof = crec.get("profiles", {})
    nulls = prof.get(col, {}).get("<null>", 0)
    if nulls * 2 > crec["rows"] or not any(v != "<null>" for v in prof.get(col, {})):
        col = "source_layer"  # the style column is empty on most rows
        nulls = 0
    vals = [(v, n) for v, n in prof.get(col, {}).items() if v != "<null>"]
    top, rest = vals[:3], vals[3:]
    cut = len(prof.get(col, {})) >= 40
    left = sum(n for _, n in rest)
    more = ("" if not rest else
            f", and {len(rest)}{'+' if cut else ''} more "
            f"{'value' if len(rest) == 1 and not cut else 'values'} "
            f"({left:,} {'row' if left == 1 else 'rows'})")
    most = ("" if not top else f" Rows by `{col}`: "
            + (f"null on {nulls:,}; " if nulls else "")
            + ", ".join(f"{v} ({n:,})" for v, n in top) + more + ".")
    return (
        f"The {layout.FAMILY_TITLES[fam]} layers ({layers}) of the Copernicus EMS Rapid Mapping "
        f"activation [{rec['code']}]({ems.ACTIVATION_PAGE.format(code=rec['code'])}), "
        f"{rec['name']} ({rec['category']}, {countries_text(rec)}; "
        + (f"event {event_time(rec)[:10]}, " if event_time(rec) else "")
        + f"activated {rec['activationTime'][:10]}): {crec['rows']:,} features "
        f"from {len(crec['source_files'])} product package(s), AOI {aois}.{most} Read "
        f"[AGENTS.md](AGENTS.md) for the values and a query.")


def processing_notes(crec: dict) -> str:
    return (
        f"Read from the EMS Rapid Mapping API (`{ems.DETAIL_URL.format(code=crec['activation'])}`) "
        f"by `tools/fetch.py`, at most one request a second. Each delivered product package (zip) "
        f"was downloaded from its `downloadPath`. `tools/stage.py` reads the GeoPackage of each "
        f"package (the shapefiles in packages from before late 2023), keeps the geometry and "
        f"values unchanged (no repair, EPSG:4326 as delivered; `area` and `elev` delivered as "
        f"text, some with a decimal comma, are read as numbers), adds the origin columns, joins the "
        f"package's source table on `or_src_id` and `dmg_src_id`, and writes Hilbert-ordered "
        f"GeoParquet 1.1 with a bbox column. The row count must equal the sum of the source "
        f"layers. PMTiles by tippecanoe (`tools/tile.py`). Map PDFs, imagery COGs and the summary "
        f"spreadsheet in the packages are not mirrored. Source packages: "
        + ", ".join(f"`{f}`" for f in crec["source_files"]) + "."
        + ("" if not family_missing(crec["family"], crec.get("missing_packages", [])) else
           " The backend answered an error for these packages of the activation, of a product "
           "type that holds this family elsewhere, so any rows of them are missing here (see "
           "`manifest/skipped.json`): "
           + ", ".join(f"`{f}`" for f in family_missing(crec["family"],
                                                       crec["missing_packages"])) + "."))


_PRODUCT = re.compile(r"_AOI\d+_([A-Z]+)_")
_family_types: dict[str, set[str]] = {}


def family_missing(fam: str, missing: list[str]) -> list[str]:
    """The MISSING packages whose product type (DEL, GRA, ...) delivers FAM in
    some other package: a delineation package holds no built-up layer."""
    if fam not in _family_types:
        _family_types[fam] = {m.group(1) for p in layout.COLLECTIONS.glob(f"*-{fam}.json")
                              for f in json.loads(p.read_text())["source_files"]
                              for m in [_PRODUCT.search(f)] if m}
    return [f for f in missing
            if (m := _PRODUCT.search(f)) is None or m.group(1) in _family_types[fam]]


def columns_meta(crec: dict) -> list[dict]:
    out = []
    for c in crec["columns"]:
        d = {"name": c["name"], "type": c["type"]}
        desc = schema.describe(c["name"])
        if desc:
            d["description"] = desc
        out.append(d)
    return out


def columns_md(crec: dict) -> str:
    """The columns of a collection: the names in one list with one link to
    the catalog's column reference (one home for each meaning;
    `table:columns` repeats it for machines), the columns with no published
    meaning, then the most common values of its profiled columns."""
    prof = crec.get("profiles", {})
    ref = up(len(crec["path"].split("/"))) + COLUMNS_DOC.name
    names = ", ".join(f"`{c['name']}`" for c in crec["columns"])
    rows = [f"{len(crec['columns'])} columns: {names}. Their meanings: the catalog's [column "
            f"reference]({ref}); types and meanings for machines: `table:columns`."
            + ("" if not (bare := [c["name"] for c in crec["columns"] if not schema.describe(c["name"])])
               else " EMS publishes no meaning for " + ", ".join(f"`{n}`" for n in bare) + "."), "",
            "| Column | Most rows here |", "|---|---|"]
    for col, vals in prof.items():
        top = ", ".join(f"{md_value(v)} ({n:,})" for v, n in list(vals.items())[:4])
        if top:
            rows.append(f"| `{col}` | {top} |")
    return "\n".join(rows)


COLUMNS_DOC = CATALOG / "columns.md"


def columns_doc(names: list[str]) -> str:
    """The column reference: every column meaning the catalog uses, once."""
    out = ["# Columns", "",
           "Generated by `tools/make_catalog.py` from `tools/schema.py`. The meaning of each "
           "column of the catalog's GeoParquet files, quoted from the [EMS product manual]"
           f"({schema.MANUAL}) where the manual defines it, and otherwise written by this mirror "
           "(the columns it adds, and a few EMS columns that the manual does not define). Each "
           "collection's "
           "README lists its own columns and links here; `table:columns` in its collection.json "
           "repeats the meanings for machines.", ""]
    for n in names:
        out += [f"## {n}", "", schema.describe(n), ""]
    return "\n".join(out)


def values_md(crec: dict) -> str:
    """One table per profiled column: the values of this file and their rows."""
    out = []
    for col, prof in crec.get("profiles", {}).items():
        if not prof:
            continue
        more = " (the 40 most common)" if len(prof) >= 40 else ""
        out += [f"`{col}`{more}:", "", "| Value | Rows |", "|---|---|"]
        out += [f"| {md_value(v)} | {n:,} |" for v, n in prof.items()]
        out.append("")
    return "\n".join(out).rstrip()


def products_md(crec: dict) -> str:
    """The product packages of the collection, by AOI."""
    rows = []
    for f in crec["source_files"]:
        m = re.search(r"_AOI(\d+)_([A-Z]+)_([A-Z]+\d*)_v(\d+)", f)
        rows.append(f"- `{f}`" + (f": AOI {m.group(1)}, {ems.PRODUCT_TYPES.get(m.group(2), m.group(2))}, "
                                  f"{'first product' if m.group(3) == 'PRODUCT' else 'monitoring ' + m.group(3)[5:].lstrip('0')}, "
                                  f"version {m.group(4)}" if m else ""))
    return "\n".join(rows)


def readme(title: str, description: str, extra: list[str], root: str | None = None) -> str:
    """A README. A collection README (ROOT: the relative path of the catalog
    root) links the licence terms that the catalog README quotes."""
    if root is not None:
        lic = [f"Full, free and open under the Copernicus data policy, with the credit line "
               f"below. The terms are quoted in the [catalog README]({root}README.md#license), from "
               f"the EMS [citation guidelines]({ems.CITATION_PAGE}).", ""]
    else:
        lic = [f"> {ems.TERMS_QUOTE}", "",
               f"Source: the Copernicus EMS [citation guidelines]({ems.CITATION_PAGE}), which also "
               f"say: \"{ems.CREDIT_RULE_QUOTE}\". See [Regulation (EU) No 377/2014]({ems.REG_377}) "
               f"and [Delegated Regulation (EU) No 1159/2013]({ems.REG_1159}).", ""]
    body = [f"# {title}", "", description, "", "## License", "", *lic]
    body += extra
    return "\n".join(body).rstrip() + "\n"


# ------------------------------------------------------------------ builders

# Versions archived by this run (tools/sync.py), by collection id.
ARCHIVES: dict[str, list[dict]] = {}


def version_assets(old: dict | None, cid: str) -> dict:
    """Earlier versions: kept from collection.json, plus the ones archived now."""
    out = {}
    if old:
        for k, a in old["assets"].items():
            if k.startswith("version-"):
                out[k] = a
    for a in ARCHIVES.get(cid, []):
        p = Path(a["path"])
        out[f"version-{a['label']}"] = {
            "href": f"./versions/{a['label']}.parquet", "type": "application/vnd.apache.parquet",
            "title": f"Earlier version, built {a['label']}",
            "description": "The GeoParquet this collection served before the sync that replaced "
                           "it. Never overwritten.",
            "roles": ["archive"], "file:size": p.stat().st_size,
            "file:checksum": file_multihash(p)}
    return out

# A second style key for families whose rows do not all carry the first:
# depth (`floodDepthA`, `waterDepthA`) and displacement (`groundMovementA`)
# rows hold a class in `value` and no `notation`.
SECOND_COLUMN = {"observed-event": ("value", "depth or displacement class (`value`)")}


def style_description(col: str, classes, second=None, what: str = "Polygons, lines and points coloured") -> str:
    def listing(cl):
        return "; ".join(f"{v} ({c})" for v, c, _n in cl) or "none"
    if second:
        return (f"{what} by `{col}`, or by `{second[0]}` where `{col}` has no class; grey: "
                f"neither. `{col}` classes: {listing(classes)}. `{second[0]}` classes: "
                f"{listing(second[1])}.")
    return f"{what} by `{col}`; grey: no value. Classes: {listing(classes)}."


def style_plan(fam: str, profiles: dict, source_layers: dict):
    """(column, title, classes, second) of a collection's default style."""
    col, reading = STYLE_COLUMN[fam]
    first = {k: v for k, v in (profiles.get(col) or {}).items() if k != "<null>"}
    second = None
    if fam in SECOND_COLUMN:
        col2, reading2 = SECOND_COLUMN[fam]
        prof2 = {k: v for k, v in (profiles.get(col2) or {}).items() if k != "<null>"}
        if prof2:
            if first:
                second = (col2, style_classes(fam, col2, prof2))
                reading = f"{reading}, or its {reading2}"
            else:
                return col2, reading2[0].upper() + reading2[1:], style_classes(fam, col2, prof2), None
    if not first:
        return "source_layer", "Layer (`source_layer`)", style_classes(fam, "source_layer", source_layers), None
    return col, reading, style_classes(fam, col, profiles[col]), second


def build_collection(rec: dict, crec: dict, data_dir: Path | None, depth: int) -> tuple[dict, str]:
    cid = crec["collection"]
    fam = crec["family"]
    cdir = CATALOG / crec["path"]
    old_path = cdir / "collection.json"
    old = json.loads(old_path.read_text()) if old_path.exists() else None
    ddir = data_dir / crec["path"] if data_dir else None
    title = collection_title(rec, fam)
    col, reading, classes, second = style_plan(fam, crec["profiles"], crec["source_layers"])
    sj = style_json(cid, fam, col, reading, classes, second=second,
                    layers=set(crec["profiles"].get("source_layer", {})) - {"<null>"} or None)
    spath = cdir / "styles" / "default.json"
    dump(spath, sj)
    sdata = spath.read_bytes()
    pm = ddir / f"{cid}.pmtiles" if ddir else None
    header = pmtiles_header(pm) if pm and pm.exists() else {
        k: v for k, v in (old or {}).items() if k.startswith("pmtiles:") and k != "pmtiles:layers"}
    assets = {
        "data": {
            "href": f"./{cid}.parquet", "type": "application/vnd.apache.parquet",
            "title": f"{rec['code']} {layout.FAMILY_TITLES[fam]}, GeoParquet",
            "description": "Every row and column of the EMS layers, merged, plus the origin and "
                           "source columns. Hilbert-ordered, with a bbox covering column. See "
                           "`table:columns`.",
            "roles": ["data"],
            **file_fields(old, "data", ddir / f"{cid}.parquet" if ddir else None),
            "table:primary_geometry": "geometry",
            "table:row_count": crec["rows"],
        },
        "pmtiles": {
            "href": f"./{cid}.pmtiles", "type": "application/vnd.pmtiles",
            "title": f"{rec['code']} {layout.FAMILY_TITLES[fam]}, PMTiles (layer: {cid})",
            "description": "Vector tiles for the default style, every feature that has a geometry from zoom 14 "
                           "(lower zooms may drop the densest features). All columns except "
                           "`source_file` and `product_version`.",
            "roles": ["visual"],
            **file_fields(old, "pmtiles", pm),
            "pmtiles:layers": [cid],
        },
        "style-default": {
            "href": "./styles/default.json", "type": "application/vnd.mapbox.style+json",
            "title": reading,
            "description": style_description(col, classes, second),
            "roles": ["style", "default"],
            "file:size": len(sdata), "file:checksum": multihash(sdata),
        },
    }
    th = ddir / "thumbnail.png" if ddir else None
    if (th and th.exists()) or (old and "thumbnail" in old.get("assets", {})):
        assets["thumbnail"] = {
            "href": "./thumbnail.png", "type": "image/png",
            "title": f"{rec['code']} {layout.FAMILY_TITLES[fam]}: default style over a light basemap",
            "description": "Render of the default style at the collection's extent, 3:2.",
            "roles": ["thumbnail"], **file_fields(old, "thumbnail", th)}
    assets.update(version_assets(old, cid))
    w, s, e, n = crec["bbox"]
    end = iso(rec["lastUpdate"])
    links = [
        link("root", up(depth) + "catalog.json", "application/json", ROOT_TITLE),
        link("parent", "../catalog.json", "application/json", f"{rec['code']} {rec['name']}"),
        link("self", f"{ems.PUBLIC_BASE}/{crec['path']}/collection.json", "application/json", title),
        link("describedby", "./README.md", "text/markdown", "Collection README"),
        link("agents", "./AGENTS.md", "text/markdown", "Collection agent guide"),
        link("via", ems.ACTIVATION_PAGE.format(code=rec["code"]), "text/html",
             f"EMS Rapid Mapping page of {rec['code']} (original source)"),
        *licence_links(),
        link("pmtiles", f"./{cid}.pmtiles", "application/vnd.pmtiles",
             f"{rec['code']} {layout.FAMILY_TITLES[fam]}, PMTiles", **{"pmtiles:layers": [cid]}),
        link("alternate", f"{BROWSER}/{crec['path']}/collection.json", "text/html",
             f"{title} in the Portolan data browser"),
        *nav_links(),
    ]
    coll = {
        "type": "Collection", "stac_version": "1.1.0", "stac_extensions": EXTENSIONS,
        "id": cid, "title": title, "description": collection_description(rec, crec),
        "license": "other",
        "keywords": ["Copernicus", "Copernicus EMS", "rapid mapping", "emergency mapping",
                     rec["category"].lower(), *rec["countries"], rec["code"]],
        "providers": [
            {"name": "European Commission, Copernicus Emergency Management Service (Joint Research Centre)",
             "description": "Produces the Rapid Mapping products on request of authorised users "
                            "and publishes them on the EMS portal.",
             "roles": ["producer", "licensor"], "url": ems.PORTAL},
            {"name": "Portolan Mirrors",
             "description": "Converts the product packages to GeoParquet and PMTiles, writes the "
                            "documentation and styles, and hosts the mirror on Source Cooperative. "
                            "Values are copied unchanged, except that `area` and `elev` delivered as text are read as numbers.",
             "roles": ["processor", "host"], "url": ems.REPO, "email": ems.CONTACT},
        ],
        "attribution": credit_activation(rec),
        "extent": {"spatial": {"bbox": [[w, s, e, n]]},
                   "temporal": {"interval": [[iso(event_time(rec)) or iso(rec["activationTime"]), end]]}},
        "updated": crec["built"],
        "ems:source_updated": end,
        "ems:activation": rec["code"],
        "processing_notes": processing_notes(crec) + event_note(rec),
        **header,
        "pmtiles:layers": [cid],
        "geoparquet:geometry_type": crec["geometry_types"],
        "table:row_count": crec["rows"],
        "table:primary_geometry": "geometry",
        "table:columns": columns_meta(crec),
        "assets": assets,
        "links": links,
    }
    extra = [
        "## Credit", "", f"Use: {credit_activation(rec)}. For one map or dataset EMS asks for the "
        f"form \"{ems.CREDIT_PRODUCT.format(year=year(rec), code=rec['code'], aoi='<AOI name>', aoi_number=1, product='<Product type>').replace('AOI01', 'AOI<nn>')}\".", "",
        f"Files: `{cid}.parquet` (GeoParquet), `{cid}.pmtiles` (tiles, layer `{cid}`), "
        "`styles/default.json`.", "",
        "## Columns", "", columns_md(crec), "",
        "## Provenance", "",
        f"From the EMS Rapid Mapping API record of {rec['code']} and its product packages; "
        f"the method (one request a second, values unchanged except text `area` and `elev` read "
        f"as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README]"
        f"({up(len(crec['path'].split('/')))}README.md#provenance) and in `processing_notes`."
        + event_note(rec), "",
        "The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file)."
        + ("" if not family_missing(crec["family"], crec.get("missing_packages", [])) else
           " Not mirrored (the backend answered an error): "
           + ", ".join(f"`{f}`" for f in family_missing(crec["family"],
                                                       crec["missing_packages"])) + "."), "",
        f"Open it in the [data browser]({BROWSER}/{crec['path']}/collection.json).",
    ]
    return coll, readme(title, coll["description"], extra, up(len(crec["path"].split("/"))))


def collection_agents(rec: dict, crec: dict) -> str:
    cid = crec["collection"]
    url = f"{ems.PUBLIC_BASE}/{crec['path']}/{cid}.parquet"
    layers = ", ".join(f"`{k}`" for k in crec["source_layers"])
    return "\n".join([
        f"# {cid}: agent guide", "",
        f"The {layout.FAMILY_TITLES[crec['family']]} layers of Copernicus EMS activation "
        f"{rec['code']} ({rec['name']}), one GeoParquet file. Generated by "
        f"`tools/make_catalog.py`.", "",
        "## Read this first", "",
        f"- Layers merged here: {layers}. Filter on `source_layer` before you count or sum.",
        f"- The [catalog agent guide]({up(len(crec['path'].split('/')))}AGENTS.md) applies: "
        "monitoring products map the same place again (do not add their areas), geometry is "
        "EPSG:4326 as delivered, coded values vary in spelling, and damage is an estimate.",
        "- Row count: `table:row_count` in [collection.json](collection.json). Column meanings: "
        "the [README](README.md) and `table:columns`.", "",
        "## Products in this file", "", products_md(crec), "",
        "## Values in this file", "",
        "Counted when the file was built. To count a column again, run the second query "
        "below with its name.", "",
        values_md(crec), "",
        "## Query", "", *collection_query(crec, url), "",
        "## Related", "", related_md(rec, crec), "",
        f"Credit: {credit_activation(rec)}.", ""])


def related_md(rec: dict, crec: dict) -> str:
    """Sibling families, the areas of interest to join on, the combined collection."""
    code = rec["code"].lower()
    depth = len(crec["path"].split("/"))
    out = [f"- The other layer families of {rec['code']}: the [activation README](../README.md)."]
    aoi = f"{code}-analysis-extent"
    if crec["family"] != "analysis-extent" and (layout.COLLECTIONS / f"{aoi}.json").exists():
        out.append(f"- `aoi_number` joins this file to the area of interest outlines in "
                   f"[{aoi}](../{aoi}/README.md) (`source_layer` = 'areaOfInterestA'). Each "
                   f"product package delivers its own outline, so keep one row per "
                   f"`aoi_number` there before you join.")
    for cid, (fam, keep, _title) in COMBINED.items():
        if fam != crec["family"]:
            continue
        link = f"[combined/{cid}]({up(depth)}combined/{cid}/README.md)"
        if keep is None:
            out.append(f"- Every activation's rows of this family: {link}, where "
                       f"`activation` = '{rec['code']}' selects these rows.")
        else:
            names = ", ".join(f"`{k}`" for k in keep)
            others = [k for k in crec["source_layers"] if k not in keep]
            out.append(f"- Every activation's {names} rows: {link}, where `activation` = "
                       f"'{rec['code']}' selects this activation's."
                       + (" The other layers of this file (" + ", ".join(f"`{k}`" for k in others)
                          + ") are not in it." if others else ""))
    return "\n".join(out)


def collection_query(crec: dict, url: str) -> list[str]:
    """A query on the most common value of the collection's style column."""
    prof = crec.get("profiles", {})
    col = STYLE_COLUMN.get(crec["family"], ("source_layer",))[0]
    if not any(v != "<null>" for v in prof.get(col, {})):
        col = None
    if col is None:
        return ["Rows by layer and product (DuckDB):", "", "```sql",
                "SELECT source_layer, product, count(*) AS n",
                f"FROM read_parquet('{url}')", "GROUP BY ALL ORDER BY ALL;", "```", "",
                "The current values of `source_layer` (replace the name to count another "
                "column):", "", "```sql", "SELECT \"source_layer\", count(*) AS n",
                f"FROM read_parquet('{url}')", "GROUP BY ALL ORDER BY n DESC;", "```"]
    value = next(v for v in prof[col] if v != "<null>")
    lit = value.replace("'", "''")
    return [f"Rows with `{col}` = `{value}`, by layer, AOI and observation (DuckDB):", "",
            "```sql",
            "SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n",
            f"FROM read_parquet('{url}')", f"WHERE \"{col}\" = '{lit}'",
            "GROUP BY ALL ORDER BY ALL;", "```", "",
            f"The current values of `{col}` (replace the name to count another column):", "",
            "```sql", f"SELECT \"{col}\", count(*) AS n", f"FROM read_parquet('{url}')",
            "GROUP BY ALL ORDER BY n DESC;", "```"]


def catalog_doc(cid: str, title: str, description: str, depth: int, path: str,
                parent_title: str, children: list[dict], extra_links=(),
                updated: str | None = None) -> dict:
    return {
        "type": "Catalog", "stac_version": "1.1.0", "stac_extensions": CAT_EXT,
        "id": cid, "title": title, "description": description, "updated": updated,
        "links": [
            link("root", up(depth) + "catalog.json", "application/json", ROOT_TITLE),
            link("parent", "../catalog.json", "application/json", parent_title),
            link("self", f"{ems.PUBLIC_BASE}/{path}/catalog.json", "application/json", title),
            link("describedby", "./README.md", "text/markdown", "Catalog README"),
            link("agents", "./AGENTS.md", "text/markdown", "Catalog agent guide"),
            *extra_links,
            *children,
            link("alternate", f"{BROWSER}/{path}/catalog.json", "text/html",
                 f"{title} in the Portolan data browser"),
            *nav_links(),
        ],
    }


def toc(children: list[tuple[str, str, str]]) -> str:
    """A README table of contents: (href, title, note)."""
    rows = ["| Entry | Notes |", "|---|---|"]
    for href, title, note in children:
        rows.append(f"| [{md_escape(title)}]({href}) | {md_escape(note)} |")
    return "\n".join(rows)


def sub_agents(title: str, what: str, depth: int) -> str:
    return "\n".join([
        f"# {title}: agent guide", "",
        f"{what} Generated by `tools/make_catalog.py`.", "",
        "- Each activation is a subcatalog. Each of its collections holds one GeoParquet file of "
        "one layer family. Follow the `child` links in [catalog.json](catalog.json).",
        "- To query across activations, read the [combined collections]"
        f"({up(depth)}combined/AGENTS.md). The [catalog root agent guide]({up(depth)}AGENTS.md) "
        "has the notes on monitoring products, coded values and damage.",
        f"- Credit every use: {ems.CREDIT_SERVICE.format(year=dt.date.today().year)}.", ""])


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path)
    ap.add_argument("--archives", type=Path,
                    help="JSON list of {collection, label, path} from tools/sync.py")
    args = ap.parse_args()
    if args.archives and args.archives.exists():
        for a in json.loads(args.archives.read_text()):
            ARCHIVES.setdefault(a["collection"], []).append(a)
    acts = {p.stem: json.loads(p.read_text()) for p in sorted(layout.MANIFEST.glob("EMSR*.json"))}
    crecs: dict[str, list[dict]] = {}
    for p in sorted(layout.COLLECTIONS.glob("*.json")):
        r = json.loads(p.read_text())
        crecs.setdefault(r["activation"], []).append(r)
    keep: set[Path] = set()

    # Activations, grouped as layout.py says.
    tree: dict[str, dict[str | None, list[str]]] = {}
    for code, rec in acts.items():
        if code not in crecs:
            continue  # no vector package yet: listed in WITHOUT_PRODUCTS
        cat = layout.category_dir(rec["category"])
        yr = rec["activationTime"][:4] if layout.grouped_by_year(rec["category"]) else None
        tree.setdefault(cat, {}).setdefault(yr, []).append(code)

    cat_names = {v: k for k, v in ems.CATEGORY_DIRS.items()}
    root_children = []
    for cat in sorted(tree):
        cname = cat_names[cat]
        years = tree[cat]
        cat_children, cat_toc, cat_updated = [], [], []
        for yr in sorted(years, key=lambda y: y or ""):
            codes = sorted(years[yr], key=lambda c: int(c[4:]))
            act_links, act_toc, yr_updated = [], [], []
            base = f"{cat}/{yr}" if yr else cat
            depth_act = 3 if yr else 2
            for code in codes:
                rec = acts[code]
                adir = CATALOG / layout.activation_dir(rec)
                coll_links, coll_toc = [], []
                for crec in sorted(crecs[code], key=lambda r: r["family"]):
                    coll, rd = build_collection(rec, crec, args.data_dir, depth_act + 1)
                    cdir = CATALOG / crec["path"]
                    dump(cdir / "collection.json", coll)
                    write_text(cdir / "README.md", rd)
                    write_text(cdir / "AGENTS.md", collection_agents(rec, crec))
                    keep.add(cdir)
                    coll_links.append(link("child", f"./{crec['collection']}/collection.json",
                                           "application/json", coll["title"]))
                    coll_toc.append((f"./{crec['collection']}/README.md", coll["title"],
                                     f"{crec['rows']:,} rows; layers "
                                     + ", ".join(crec["source_layers"])))
                title = f"{code} {rec['name']}"
                missing = sorted({m for r in crecs[code] for m in r.get("missing_packages", [])})
                desc = activation_description(rec, len(coll_links), missing)
                doc = catalog_doc(code.lower(), title, desc, depth_act,
                                  str(layout.activation_dir(rec)),
                                  f"{cname} activations, {yr}" if yr else f"{cname} activations",
                                  coll_links,
                                  [link("via", ems.ACTIVATION_PAGE.format(code=code), "text/html",
                                        f"EMS Rapid Mapping page of {code} (original source)"),
                                   *licence_links()],
                                  updated=max(r["built"] for r in crecs[code]))
                cat_updated.append(doc["updated"])
                yr_updated.append(doc["updated"])
                dump(adir / "catalog.json", doc)
                extra = ["## Credit", "", f"{credit_activation(rec)}.", "",
                         "## Collections", "", toc(coll_toc), "",
                         "## Products", "", "As the EMS API lists them; only finished products "
                         "have a package.", "", products_table(rec, set(missing)), ""]
                if rec.get("reportLink"):
                    extra += [f"EMS situational report: [{rec['reportLink']}]({rec['reportLink']}).", ""]
                write_text(adir / "README.md", readme(title, desc, extra))
                write_text(adir / "AGENTS.md", sub_agents(title, f"Activation {code}.", depth_act))
                keep.add(adir)
                act_links.append(link("child", f"./{code.lower()}/catalog.json", "application/json", title))
                act_toc.append((f"./{code.lower()}/README.md", title,
                                f"{rec['activationTime'][:10]}; {countries_text(rec)}"))
            if yr:
                ydir = CATALOG / cat / yr
                title = f"{cname} activations, {yr}"
                desc = (f"Copernicus EMS Rapid Mapping activations of category {cname} "
                        f"activated in {yr}, one subcatalog per activation.")
                doc = catalog_doc(f"{cat}-{yr}", title, desc, 2, base, f"{cname} activations",
                                  act_links, updated=max(yr_updated))
                dump(ydir / "catalog.json", doc)
                write_text(ydir / "README.md", readme(title, desc, ["## Activations", "", toc(act_toc), ""]))
                write_text(ydir / "AGENTS.md", sub_agents(title, desc, 2))
                keep.add(ydir)
                cat_children.append(link("child", f"./{yr}/catalog.json", "application/json", title))
                cat_toc.append((f"./{yr}/README.md", title, f"{len(codes)} activations"))
            else:
                cat_children += act_links
                cat_toc += act_toc
        cdir = CATALOG / cat
        title = f"{cname} activations"
        desc = (f"Copernicus EMS Rapid Mapping activations of category {cname}"
                + (", grouped by year of activation." if None not in years else
                   ", one subcatalog per activation."))
        doc = catalog_doc(cat, title, desc, 1, cat, ROOT_TITLE, cat_children,
                          updated=max(cat_updated))
        dump(cdir / "catalog.json", doc)
        write_text(cdir / "README.md", readme(title, desc, ["## Contents", "", toc(cat_toc), ""]))
        write_text(cdir / "AGENTS.md", sub_agents(title, desc, 1))
        keep.add(cdir)
        root_children.append(link("child", f"./{cat}/catalog.json", "application/json", title))

    # Combined collections.
    comb_links, comb_updated = [], []
    for cid, (fam, _keep, ctitle) in COMBINED.items():
        p = COMBINED_RECORDS / f"{cid}.json"
        if not p.exists():
            continue
        crec = json.loads(p.read_text())
        coll, rd = build_combined(crec, ctitle, args.data_dir, _keep)
        cdir = CATALOG / crec["path"]
        dump(cdir / "collection.json", coll)
        write_text(cdir / "README.md", rd)
        keep.add(cdir)
        write_text(cdir / "AGENTS.md", combined_agents(crec, ctitle))
        comb_updated.append(coll["updated"])
        comb_links.append(link("child", f"./{cid}/collection.json", "application/json", coll["title"]))
    if comb_links:
        title = "Combined collections"
        desc = ("Every activation in one file per layer family, with the activation's category, "
                "countries, name and times on each row: query across activations here. Read "
                "[AGENTS.md](AGENTS.md).")
        doc = catalog_doc("combined", title, desc, 1, "combined", ROOT_TITLE, comb_links,
                          updated=max(comb_updated))
        dump(CATALOG / "combined" / "catalog.json", doc)
        write_text(CATALOG / "combined" / "README.md",
                   readme(title, desc, ["## Collections", "",
                                        toc([(l["href"].replace("collection.json", "README.md"),
                                              l["title"], "") for l in comb_links]), ""]))
        keep.add(CATALOG / "combined")
        root_children.insert(0, link("child", "./combined/catalog.json", "application/json", title))

    used = {c["name"] for rs in crecs.values() for r in rs for c in r["columns"]}
    used |= {c["name"] for p in COMBINED_RECORDS.glob("*.json")
             for c in json.loads(p.read_text())["columns"]}
    write_text(COLUMNS_DOC, columns_doc(sorted(n for n in used if schema.describe(n))))
    without = [acts[c] for c in sorted(acts, key=lambda c: int(c[4:])) if c not in crecs]
    write_text(WITHOUT_PRODUCTS, without_products_md(without))

    # Root.
    rpath = CATALOG / "catalog.json"
    root = json.loads(rpath.read_text())
    root["links"] = [l for l in root["links"] if l["rel"] != "child"]
    at = next(i for i, l in enumerate(root["links"]) if l["rel"] == "alternate") \
        if any(l["rel"] == "alternate" for l in root["links"]) else len(root["links"])
    root["links"][at:at] = root_children
    built = [r["built"] for rs in crecs.values() for r in rs] + comb_updated
    if built:
        root["updated"] = max(built)
    dump(rpath, root)

    # Remove what no record produced (a dropped activation or family).
    for p in sorted(CATALOG.rglob("*"), key=lambda p: -len(p.parts)):
        if not p.is_dir() or p == CATALOG or p.name in ("styles", "_assets"):
            continue
        if p.parent.name == "styles":
            continue
        if not any(p == k or k.is_relative_to(p) for k in keep):
            if any(h.is_relative_to(p) for h in HAND_WRITTEN):
                continue
            shutil.rmtree(p)
            print(f"removed {p.relative_to(ROOT)}")
    print(f"{sum(len(v) for v in crecs.values())} activation collections, "
          f"{len(comb_links)} combined collections")
    return 0


def build_combined(crec: dict, ctitle: str, data_dir: Path | None,
                   keep: tuple[str, ...] | None = None) -> tuple[dict, str]:
    cid = crec["collection"]
    fam = crec["family"]
    cdir = CATALOG / crec["path"]
    old_path = cdir / "collection.json"
    old = json.loads(old_path.read_text()) if old_path.exists() else None
    ddir = data_dir / crec["path"] if data_dir else None
    title = f"Copernicus EMS Rapid Mapping: {ctitle[0].lower() + ctitle[1:]}"
    styles = {}
    if fam == "observed-event":
        styles["category"] = ("category", "Hazard category of the activation (`category`)")
        styles["notation"] = ("notation", "What each observed-event feature shows (`notation`)")
    elif fam == "built-up":
        styles["damage"] = ("damage_gra", "Damage grading (`damage_gra`)")
    else:
        styles["category"] = ("category", "Hazard category of the activation (`category`)")
    assets = {}
    pm = ddir / f"{cid}.pmtiles" if ddir else None
    header = pmtiles_header(pm) if pm and pm.exists() else {
        k: v for k, v in (old or {}).items() if k.startswith("pmtiles:") and k != "pmtiles:layers"}
    assets["data"] = {
        "href": f"./{cid}.parquet", "type": "application/vnd.apache.parquet",
        "title": f"{ctitle}, GeoParquet",
        "description": f"{rows_from(fam, keep)}, plus the "
                       "activation columns (`category`, `countries`, `activation_name`, "
                       "`event_time`, `activation_time`, `activation_year`). Hilbert-ordered at "
                       "the last full build; the rows of activations updated since then follow, "
                       "Hilbert-ordered among themselves. With a bbox covering column.",
        "roles": ["data"], **file_fields(old, "data", ddir / f"{cid}.parquet" if ddir else None),
        "table:primary_geometry": "geometry", "table:row_count": crec["rows"]}
    assets["pmtiles"] = {
        "href": f"./{cid}.pmtiles", "type": "application/vnd.pmtiles",
        "title": f"{ctitle}, PMTiles (layer: {cid})",
        "description": "Vector tiles for the styles, zoom 0 to 10; where tiles are dense, "
                       "features are dropped to keep them small. The per-activation collections "
                       "have every feature that has a geometry to zoom 14. All columns except "
                       "`source_file` and `product_version`.",
        "roles": ["visual"], **file_fields(old, "pmtiles", pm), "pmtiles:layers": [cid, f"{cid}-points"]}
    for i, (sid, (col, reading)) in enumerate(styles.items()):
        prof = crec["profiles"].get(col, {})
        classes = style_classes(fam, col, prof)
        second = None
        if fam in SECOND_COLUMN and col == STYLE_COLUMN[fam][0]:
            col2, reading2 = SECOND_COLUMN[fam]
            if any(k != "<null>" for k in crec["profiles"].get(col2, {})):
                second = (col2, style_classes(fam, col2, crec["profiles"][col2]))
                reading = f"{reading}, or its {reading2}"
        sj = style_json(cid, fam, col, reading, classes, second=second,
                        layers=set(crec["profiles"].get("source_layer", {})) - {"<null>"} or None)
        spath = cdir / "styles" / f"{sid}.json"
        dump(spath, sj)
        sdata = spath.read_bytes()
        assets[f"style-{sid}"] = {
            "href": f"./styles/{sid}.json", "type": "application/vnd.mapbox.style+json",
            "title": reading,
            "description": style_description(col, classes, second, what="Coloured"),
            "roles": ["style", "default"] if i == 0 else ["style"],
            "file:size": len(sdata), "file:checksum": multihash(sdata)}
    th = ddir / "thumbnail.png" if ddir else None
    if (th and th.exists()) or (old and "thumbnail" in old.get("assets", {})):
        assets["thumbnail"] = {
            "href": "./thumbnail.png", "type": "image/png",
            "title": f"{ctitle}: default style over a light basemap",
            "description": "Render of the default style at the collection's extent, 3:2.",
            "roles": ["thumbnail"], **file_fields(old, "thumbnail", th)}
    w, s, e, n = crec["bbox"]
    acts, inputs = combined_inputs(fam, keep)
    first = min(event_time(a) or a["activationTime"] for a in acts)
    last = max(a["lastUpdate"] for a in acts)
    built = crec["built"]
    desc = (f"{ctitle} of the public Copernicus EMS Rapid Mapping activations "
            f"([EMS portal]({ems.PORTAL})) in one GeoParquet file: "
            f"{rows_from(fam, keep)[0].lower() + rows_from(fam, keep)[1:]}, with the activation's "
            f"category, countries, name and times on each row. Use it to query across "
            f"activations, for example {COMBINED_EXAMPLE[fam]}. The "
            f"`activation` column links each row to its activation subcatalog. Credit: "
            f"{ems.CREDIT_SERVICE.format(year=last[:4])}. Read [AGENTS.md](AGENTS.md).")
    links = [
        link("root", "../../catalog.json", "application/json", ROOT_TITLE),
        link("parent", "../catalog.json", "application/json", "Combined collections"),
        link("self", f"{ems.PUBLIC_BASE}/{crec['path']}/collection.json", "application/json", title),
        link("describedby", "./README.md", "text/markdown", "Collection README"),
        link("agents", "./AGENTS.md", "text/markdown", "Collection agent guide"),
        link("via", ems.PORTAL, "text/html", "EMS Rapid Mapping activations (original source)"),
        *licence_links(),
        link("pmtiles", f"./{cid}.pmtiles", "application/vnd.pmtiles", f"{ctitle}, PMTiles",
             **{"pmtiles:layers": [cid, f"{cid}-points"]}),
        link("alternate", f"{BROWSER}/{crec['path']}/collection.json", "text/html",
             f"{title} in the Portolan data browser"),
        *nav_links(),
    ]
    coll = {
        "type": "Collection", "stac_version": "1.1.0", "stac_extensions": EXTENSIONS,
        "id": cid, "title": title, "description": desc, "license": "other",
        "keywords": ["Copernicus", "Copernicus EMS", "rapid mapping", "emergency mapping",
                     "disasters", "global"],
        "providers": [
            {"name": "European Commission, Copernicus Emergency Management Service (Joint Research Centre)",
             "description": "Produces the Rapid Mapping products on request of authorised users "
                            "and publishes them on the EMS portal.",
             "roles": ["producer", "licensor"], "url": ems.PORTAL},
            {"name": "Portolan Mirrors",
             "description": "Converts the product packages to GeoParquet and PMTiles, merges them "
                            "across activations, writes the documentation and styles, and hosts "
                            "the mirror on Source Cooperative. Values are copied unchanged, except that `area` and `elev` delivered as text are read as numbers.",
             "roles": ["processor", "host"], "url": ems.REPO, "email": ems.CONTACT},
        ],
        "attribution": ems.CREDIT_SERVICE.format(year=last[:4]),
        "extent": {"spatial": {"bbox": [[w, s, e, n]]},
                   "temporal": {"interval": [[iso(first), iso(last)]]}},
        "updated": built,
        "ems:source_updated": iso(last),
        "processing_notes": ("Built by `tools/combine.py` from the GeoParquet of every activation "
                             "collection of the family (see each collection's processing notes), "
                             "with the activation fields of the API added; the row count must "
                             "equal the sum of its inputs."
                             + case_note(inputs, crec)
                             + " PMTiles by tippecanoe." + missing_note(fam)
                             + combined_event_note(acts)),
        **header,
        "pmtiles:layers": [cid, f"{cid}-points"],
        "geoparquet:geometry_type": crec["geometry_types"],
        "table:row_count": crec["rows"],
        "table:primary_geometry": "geometry",
        "table:columns": columns_meta(crec),
        "assets": assets, "links": links,
    }
    extra = ["## Credit", "", f"Use: {ems.CREDIT_SERVICE.format(year=last[:4])}; for the rows of one "
             "activation, its credit line (in its subcatalog README).", "",
             "## Columns", "", columns_md(crec), "", "## Provenance", "", coll["processing_notes"],
             "", "Query recipes: [AGENTS.md](AGENTS.md)."]
    return coll, readme(title, desc, extra, up(len(crec["path"].split("/"))))


COMBINED_EXAMPLE = {
    "observed-event": "every flood delineation in one country and year",
    "built-up": "the buildings graded destroyed in one country and year",
    "analysis-extent": "the areas mapped in one country and year",
}


def combined_inputs(fam: str, keep: tuple[str, ...] | None) -> tuple[list[dict], list[dict]]:
    """The API records of the activations that have rows in a combined
    collection, and their collection records. An activation whose collection
    holds none of the KEEP layers, or that has no collection, is left out:
    it sets neither the extent nor the notes."""
    inputs = [r for p in sorted(layout.COLLECTIONS.glob(f"*-{fam}.json"))
              for r in [json.loads(p.read_text())]
              if not keep or set(keep) & set(r["source_layers"])]
    codes = sorted({r["activation"] for r in inputs})
    return [json.loads((layout.MANIFEST / f"{c}.json").read_text()) for c in codes], inputs


def case_note(inputs: list[dict], crec: dict) -> str:
    """A sentence naming the input column spellings that combine.py folded
    into one column; empty when the inputs have none or the combined record
    still holds two spellings."""
    spell: dict[str, set[str]] = {}
    for r in inputs:
        for c in r["columns"]:
            spell.setdefault(c["name"].lower(), set()).add(c["name"])
    groups = [sorted(v) for v in spell.values() if len(v) > 1]
    names = [c["name"].lower() for c in crec["columns"]]
    if not groups or len(set(names)) != len(names):
        return ""
    return (" Column names that differ only by case between packages are one column: "
            + "; ".join(" and ".join(f"`{n}`" for n in g) for g in sorted(groups)) + ".")


def combined_event_note(acts: list[dict]) -> str:
    """The activations whose eventTime the extent does not use, as a sentence."""
    odd = [a for a in acts if a.get("eventTime") and event_time(a) is None]
    if not odd:
        return ""
    return (" The API gives an event time more than a year before the activation for "
            + ", ".join(f"{a['code']} ({a['eventTime'][:10]})" for a in odd)
            + "; the temporal extent uses the activation time for them, and their `event_time` "
              "values are kept as delivered.")


def rows_from(fam: str, keep: tuple[str, ...] | None) -> str:
    """What the rows of a combined collection are, as a sentence start."""
    title = layout.FAMILY_TITLES[fam]
    if not keep:
        return f"The rows of every activation collection of the {title} family"
    layers = " and ".join(f"`{k}`" for k in keep)
    return (f"Only the {layers} rows of every activation collection of the {title} family (the "
            f"other layers of the family, such as image footprints and not-analysed areas, are in "
            f"the per-activation collections)")


def missing_note(fam: str) -> str:
    """The packages of the family the backend refused, as a sentence; else empty."""
    missing = family_missing(fam, sorted({m for p in layout.COLLECTIONS.glob(f"*-{fam}.json")
                                          for m in json.loads(p.read_text()).get("missing_packages", [])}))
    if not missing:
        return ""
    return (" The backend answered an error for these packages, of a product type that holds "
            "this family elsewhere, so any rows of them are missing (see `manifest/skipped.json`): "
            + ", ".join(f"`{m}`" for m in missing) + ".")


WITHOUT_PRODUCTS = CATALOG / "without-vector-products.md"


def without_products_md(acts: list[dict]) -> str:
    """The public activations with no vector package, with their product status."""
    rows = ["| Activation | Name | Activated | Product status |", "|---|---|---|---|"]
    for a in acts:
        status = sorted({(p.get("version") or {}).get("statusCode") or "none"
                         for aoi in a["aois"] for p in aoi["products"]})
        names = {"F": "finished", "N": "not produced", "W": "waiting for data",
                 "I": "in production", "none": "no product listed"}
        reasons = sorted({md_escape((p.get("version") or {}).get("reason") or "")
                          for aoi in a["aois"] for p in aoi["products"]} - {""})
        text = ", ".join(names.get(s, s) for s in status)
        if reasons:
            text += ": " + "; ".join(reasons)
        rows.append(f"| [{a['code']}]({ems.ACTIVATION_PAGE.format(code=a['code'])}) | "
                    f"{md_escape(a['name'])} | {a['activationTime'][:10]} | {text} |")
    return "\n".join([
        "# Activations without vector products", "",
        "Generated by `tools/make_catalog.py`. The public EMS API lists these activations, but "
        "none of their products has a vector package (yet), so they have no subcatalog here. "
        "The status is that of the API; the daily sync adds an activation when a package "
        "appears.", "", *rows, ""])


def combined_agents(crec: dict, ctitle: str) -> str:
    cid = crec["collection"]
    url = f"{ems.PUBLIC_BASE}/combined/{cid}/{cid}.parquet"
    return "\n".join([
        f"# {cid}: agent guide", "",
        f"{ctitle}, every public activation in one GeoParquet file. Generated by "
        "`tools/make_catalog.py`. The query recipes for all combined collections are in the "
        "[combined agent guide](../AGENTS.md).", "",
        "- One row per feature of an activation layer, with the activation's `category`, "
        "`countries` (a list), `activation_name`, `event_time`, `activation_time` and "
        "`activation_year` added.",
        "- `source_layer` names the EMS layer; `monitoring_number` separates a first product (0) "
        "from its monitoring products, which map the same place again.",
        "- Row count: `table:row_count` in [collection.json](collection.json).", "",
        "## Columns", "", columns_md(crec), "",
        "## Query", "", "Rows by hazard category (DuckDB):", "", "```sql",
        "SELECT category, count(*) AS n",
        f"FROM read_parquet('{url}')", "GROUP BY ALL ORDER BY n DESC;", "```", ""])


if __name__ == "__main__":
    raise SystemExit(main())
