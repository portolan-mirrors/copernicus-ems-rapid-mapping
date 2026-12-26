#!/usr/bin/env python3
"""Render <data-dir>/<path>/thumbnail.png for each collection with chiitiler.

Adapted from portolan-mirrors/ncei-hazards (itself from the
portolan-thumbnails skill). It frames the activation's AOIs to 3:2 in Web
Mercator (render(): a sparse collection falls back to its own extent
or its largest feature, and a combined collection to its world extent), draws the default style over the local PMTiles on the Esri World
Light Gray canvas, and runs the skill's Gate 1: a probe with no basemap must
differ from a blank render and draw at least MIN_DRAWN pixels. A render that fails
keeps the previous image and is reported; the script then exits 1. Gate 2,
looking at the images, stays a person's or an agent's job (contact sheets:
tools/contact_sheet.py). With --fallback, a new collection left with no
thumbnail at all gets a plain render of its GeoParquet (fallback()).

The thumbnails live in the bucket with the data, not in git: there are more
than a thousand of them.

Start chiitiler first:

    CHIITILER_PORT=13654 CHIITILER_PROCESSES=0 CHIITILER_CACHE_METHOD=none \\
        npx tsx src/main.ts

    python3 tools/thumbnail.py --data-dir ../copernicus-ems-rapid-mapping-work/publish [--only id,id]

Run tools/make_catalog.py again afterwards so file:size and file:checksum
follow the new images.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
BASEMAP = ("https://services.arcgisonline.com/ArcGIS/rest/services/Canvas/"
           "World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}")
R = 6378137.0


def mx(lon: float) -> float:
    return math.radians(lon) * R


def my(lat: float) -> float:
    lat = max(min(lat, 85.05112878), -85.05112878)
    return R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def inv_mx(x: float) -> float:
    return math.degrees(x / R)


def inv_my(y: float) -> float:
    return math.degrees(2 * math.atan(math.exp(y / R)) - math.pi / 2)


def frame(w: float, s: float, e: float, n: float, target=1.5, margin=0.06, min_size=1500.0):
    """Margin, a minimum frame size in metres, then grow the short axis to 3:2."""
    x0, x1, y0, y1 = mx(w), mx(e), my(s), my(n)
    dx, dy = (x1 - x0) * margin, (y1 - y0) * margin
    x0, x1, y0, y1 = x0 - dx, x1 + dx, y0 - dy, y1 + dy
    if x1 - x0 < min_size:
        c = (x0 + x1) / 2
        x0, x1 = c - min_size / 2, c + min_size / 2
    if y1 - y0 < min_size / target:
        c = (y0 + y1) / 2
        y0, y1 = c - min_size / target / 2, c + min_size / target / 2
    width, height = x1 - x0, y1 - y0
    if width / height < target:
        pad = (height * target - width) / 2
        x0, x1 = x0 - pad, x1 + pad
    elif width / height > target:
        pad = (width / target - height) / 2
        y0, y1 = y0 - pad, y1 + pad
    half = math.pi * R
    if x1 - x0 > 2 * half:
        x0, x1 = -half, half
        cy, hh = (y0 + y1) / 2, (x1 - x0) / target / 2
        y0, y1 = cy - hh, cy + hh
    for lo, hi, axis in ((x0, x1, "x"), (y0, y1, "y")):
        if hi > half:
            lo, hi = lo - (hi - half), half
        elif lo < -half:
            lo, hi = -half, hi - lo - half
        if axis == "x":
            x0, x1 = lo, hi
        else:
            y0, y1 = lo, hi
    return inv_mx(x0), inv_my(y0), inv_mx(x1), inv_my(y1)


# Gate 1. The skill's size test (probe 15% larger than blank) fails a
# collection of one or two points, such as a single camp. This gate counts
# the pixels the data drew on white instead.
MIN_DRAWN = 12
# About 1% of the 256-pixel-wide probe: below it a thumbnail looks empty.
GOOD_DRAWN = 450


def drawn_pixels(png: bytes) -> int:
    from io import BytesIO
    from PIL import Image
    im = Image.open(BytesIO(png)).convert("RGB")
    return sum(1 for px in im.get_flattened_data() if px != (255, 255, 255))


def aoi_bbox(code: str | None):
    """The bbox of an activation's AOIs, from its manifest record.

    Image footprints reach far past the mapped area, so the AOIs are the
    first framing tried: the collections of an activation that draw enough
    there share one frame. A sparse collection can use its extent or its
    largest feature instead (render()).
    """
    if not code:
        return None
    rec = json.loads((ROOT / "manifest" / "activations" / f"{code}.json").read_text())
    xs, ys = [], []
    for a in rec["aois"]:
        for x, y in re.findall(r"(-?[\d.]+) (-?[\d.]+)", a.get("extent") or ""):
            xs.append(float(x))
            ys.append(float(y))
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None


def clip(port: int, style: dict, bbox: tuple, width: int) -> bytes:
    q = ",".join(f"{v:.7f}" for v in bbox)
    req = urllib.request.Request(
        f"http://localhost:{port}/clip.png?bbox={q}&size={width}&quality=100",
        data=json.dumps({"style": style}).encode(), method="POST",
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.read()


def largest_feature_bbox(parquet: Path):
    """The bbox of the feature with the largest bbox: the last framing to try,
    for a few small features spread far apart."""
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    if not parquet.exists():
        return None
    col = pq.read_table(parquet, columns=["bbox"]).column("bbox").combine_chunks()
    f = {k: col.field(k) for k in ("xmin", "ymin", "xmax", "ymax")}
    area = pc.multiply(pc.subtract(f["xmax"], f["xmin"]), pc.subtract(f["ymax"], f["ymin"]))
    area = pc.if_else(pc.is_valid(col), area, None)
    if area.null_count == len(area):
        return None
    i = pc.index(area, pc.max(area)).as_py()
    return [f[k][i].as_py() for k in ("xmin", "ymin", "xmax", "ymax")]


def framings(coll: dict, combined: bool, parquet: Path):
    """The framings to try, in order: the activation's AOIs, the collection
    extent, then (not for a combined collection, which keeps its world
    framing) the largest feature. Lazy: the largest feature is read only
    when the first two do not draw enough."""
    aoi = aoi_bbox(coll.get("ems:activation"))
    if aoi:
        yield aoi
    yield coll["extent"]["spatial"]["bbox"][0]
    if not combined:
        biggest = largest_feature_bbox(parquet)
        if biggest:
            yield biggest


def render(cpath: Path, data_dir: Path, port: int, size: int) -> str:
    cdir = cpath.parent
    rel = cdir.relative_to(CATALOG)
    coll = json.loads(cpath.read_text())
    cid = coll["id"]
    default = next(x for x in coll["assets"].values()
                   if "style" in x["roles"] and "default" in x["roles"])
    style = json.loads((cdir / default["href"]).read_text())
    pmtiles = (data_dir / rel / f"{cid}.pmtiles").resolve()
    with pmtiles.open("rb") as f:
        head = f.read(127)
    if len(head) < 127 or head[:7] != b"PMTiles":
        return f"{cid}: {pmtiles} is not a PMTiles v3 archive"
    src = {"type": "vector", "tiles": [f"pmtiles://{pmtiles}/{{z}}/{{x}}/{{y}}"],
           "minzoom": head[100], "maxzoom": head[101]}
    white = {"id": "background", "type": "background", "paint": {"background-color": "#ffffff"}}
    layers = [dict(layer, source="data") for layer in style["layers"]]
    render_style = {**style, "sources": {"data": src, "basemap": {
        "type": "raster", "tiles": [BASEMAP], "tileSize": 256, "maxzoom": 15}},
        "layers": [white, {"id": "basemap", "type": "raster", "source": "basemap",
                           "paint": {"raster-opacity": 0.6}}] + layers}
    probe = {**style, "sources": {"data": src}, "layers": [white] + layers}
    blank = {"version": 8, "sources": {}, "layers": [white]}
    # Frame on the activation's AOIs. When the features draw less than
    # GOOD_DRAWN pixels there (a few buildings in a large AOI), also try the
    # collection's own extent and its largest feature, and keep the framing
    # that draws the most.
    # A combined collection keeps its world framing: it shows where EMS mapped.
    combined = rel.parts[0] == "combined"
    best = None  # (drawn, image)
    drawn = 0
    for w, s, e, n in framings(coll, combined, data_dir / rel / f"{cid}.parquet"):
        bbox = frame(w, max(s, -58.0), e, min(n, 78.0))
        try:
            image = clip(port, render_style, bbox, size)
            p, b = clip(port, probe, bbox, 256), clip(port, blank, bbox, 256)
        except OSError as exc:
            if best is not None:
                break  # keep the image that already passed the gate
            return f"{cid}: render failed ({exc})"
        drawn = drawn_pixels(p)
        if hashlib.sha256(p).digest() == hashlib.sha256(b).digest() or drawn < MIN_DRAWN:
            continue
        if best is None or drawn > best[0]:
            best = (drawn, image)
        if drawn >= GOOD_DRAWN:
            break  # the first framing that shows enough wins (AOI first)
    if best is None:
        return f"{cid}: gate1=FAIL drawn={drawn} pixels; the previous thumbnail stays"
    image = best[1]
    dest = data_dir / rel / "thumbnail.png"
    tmp = dest.with_suffix(".png.tmp")
    tmp.write_bytes(image)
    os.replace(tmp, dest)
    return ""


def has_thumbnail(cpath: Path, data_dir: Path) -> bool:
    """A thumbnail in the data dir, or one the bucket already serves."""
    if (data_dir / cpath.parent.relative_to(CATALOG) / "thumbnail.png").exists():
        return True
    return "thumbnail" in json.loads(cpath.read_text()).get("assets", {})


def fallback(cpath: Path, data_dir: Path, size: int) -> str:
    """A plain 3:2 render of the GeoParquet without basemap or server.

    Only for a new collection whose chiitiler render failed or could not run:
    every collection then has a thumbnail, and a later run with a server
    replaces it (the sync renders every rebuilt collection again).
    """
    import geopandas as gpd
    from PIL import Image, ImageDraw
    cdir = cpath.parent
    rel = cdir.relative_to(CATALOG)
    coll = json.loads(cpath.read_text())
    cid = coll["id"]
    g = gpd.read_parquet(data_dir / rel / f"{cid}.parquet", columns=["geometry"])
    w, s, e, n = aoi_bbox(coll.get("ems:activation")) or coll["extent"]["spatial"]["bbox"][0]
    x0, y0, x1, y1 = frame(w, max(s, -58.0), e, min(n, 78.0))
    X0, X1, Y0, Y1 = mx(x0), mx(x1), my(y0), my(y1)
    W, H = size, round(size / 1.5)
    im = Image.new("RGB", (W, H), (244, 244, 244))
    d = ImageDraw.Draw(im)

    def px(lon, lat):
        return ((mx(lon) - X0) / (X1 - X0) * W, (Y1 - my(lat)) / (Y1 - Y0) * H)

    colour = (214, 39, 40)
    for geom in g.geometry.dropna():
        parts = getattr(geom, "geoms", [geom])
        for part in parts:
            if part.geom_type == "Polygon":
                d.polygon([px(*c[:2]) for c in part.exterior.coords], fill=(236, 140, 140),
                          outline=(120, 20, 20))
            elif part.geom_type == "LineString":
                d.line([px(*c[:2]) for c in part.coords], fill=colour, width=2)
            elif part.geom_type == "Point":
                x, y = px(part.x, part.y)
                d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=colour, outline=(60, 60, 60))
    dest = data_dir / rel / "thumbnail.png"
    tmp = dest.with_suffix(".png.tmp")
    im.save(tmp, format="PNG")
    os.replace(tmp, dest)
    return f"{cid}: fallback thumbnail written (no basemap)"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, required=True)
    ap.add_argument("--port", type=int, default=int(os.environ.get("CHIITILER_PORT", 13654)))
    ap.add_argument("--size", type=int, default=900)
    ap.add_argument("--only", default="", help="comma-separated collection ids")
    ap.add_argument("--missing", action="store_true", help="only collections with no thumbnail")
    ap.add_argument("--fallback", action="store_true",
                    help="write a plain render for a collection left with no thumbnail at all")
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    only = {i for i in a.only.split(",") if i}
    todo = []
    for cpath in sorted(CATALOG.rglob("collection.json")):
        cid = cpath.parent.name
        if only and cid not in only:
            continue
        if a.missing and (a.data_dir / cpath.parent.relative_to(CATALOG) / "thumbnail.png").exists():
            continue
        if not (a.data_dir / cpath.parent.relative_to(CATALOG) / f"{cid}.pmtiles").exists():
            continue  # not rebuilt here: the bucket keeps its thumbnail
        todo.append(cpath)
    try:
        urllib.request.urlopen(f"http://localhost:{a.port}/health", timeout=10).read()
        server = True
    except OSError as exc:
        print(f"no chiitiler on port {a.port} ({exc})")
        server = False
    errs = []
    if server:
        with ThreadPoolExecutor(a.jobs) as pool:
            errs = [e for e in pool.map(lambda c: render(c, a.data_dir, a.port, a.size), todo) if e]
        for e in errs:
            print(e)
        print(f"{len(todo) - len(errs)} of {len(todo)} thumbnails rendered")
    if a.fallback:
        for cpath in todo:
            if not has_thumbnail(cpath, a.data_dir):
                print(fallback(cpath, a.data_dir, a.size))
        return 0
    return 1 if errs or not server else 0


if __name__ == "__main__":
    raise SystemExit(main())
