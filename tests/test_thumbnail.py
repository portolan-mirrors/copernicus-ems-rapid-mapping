#!/usr/bin/env python3
"""Unit tests of the framing choice in tools/thumbnail.py render(), with a
stub in place of the chiitiler server.

Skips (exit 0) when Pillow or pyarrow is not installed, as in the light CI
job.

    python3 tests/test_thumbnail.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

try:
    import pyarrow as pa
    import pyarrow.parquet as pq
    from PIL import Image
except ImportError:
    print("skip  Pillow or pyarrow is not installed")
    raise SystemExit(0)

import thumbnail  # noqa: E402

failures = []


def check(cond: bool, msg: str) -> None:
    print(("ok    " if cond else "FAIL  ") + msg)
    if not cond:
        failures.append(msg)


def png(drawn: int, tag: int = 0) -> bytes:
    """A 256x171 white PNG with DRAWN non-white pixels; TAG sets one pixel's
    blue so that two images of the same count differ."""
    im = Image.new("RGB", (256, 171), (255, 255, 255))
    for i in range(drawn):
        im.putpixel((i % 256, i // 256), (0, 0, tag % 255))
    out = BytesIO()
    im.save(out, "PNG")
    return out.getvalue()


AOI = (10.0, 40.0, 11.0, 41.0)
EXTENT = (10.2, 40.2, 10.8, 40.8)
BIG = (10.4, 40.4, 10.5, 40.5)


def setup(tmp: Path, rel: str, activation: str | None):
    """A catalog with one collection at REL, its data dir and manifest."""
    root = tmp / "repo"
    cdir = root / "catalog" / rel
    cdir.mkdir(parents=True)
    cid = cdir.name
    (cdir / "style.json").write_text(json.dumps({"version": 8, "layers": [
        {"id": "x", "type": "fill", "source-layer": cid}]}))
    coll = {"id": cid, "extent": {"spatial": {"bbox": [list(EXTENT)]}},
            "assets": {"style": {"href": "./style.json", "roles": ["style", "default"]}}}
    if activation:
        coll["ems:activation"] = activation
        (root / "manifest" / "activations").mkdir(parents=True)
        w, s, e, n = AOI
        (root / "manifest" / "activations" / f"{activation}.json").write_text(json.dumps(
            {"aois": [{"extent": f"POLYGON(({w} {s}, {e} {s}, {e} {n}, {w} {n}, {w} {s}))"}]}))
    (cdir / "collection.json").write_text(json.dumps(coll))
    data = tmp / "data" / rel
    data.mkdir(parents=True)
    head = bytearray(b"PMTiles\x03" + bytes(119))
    head[100], head[101] = 0, 14
    (data / f"{cid}.pmtiles").write_bytes(bytes(head))
    bbox = pa.array([{"xmin": BIG[0], "ymin": BIG[1], "xmax": BIG[2], "ymax": BIG[3]},
                     {"xmin": 10.6, "ymin": 40.6, "xmax": 10.61, "ymax": 40.61}])
    pq.write_table(pa.table({"bbox": bbox}), data / f"{cid}.parquet")
    thumbnail.ROOT, thumbnail.CATALOG = root, root / "catalog"
    return cdir / "collection.json", tmp / "data", data / "thumbnail.png"


def near(a, b) -> bool:
    return all(abs(x - y) < 1e-6 for x, y in zip(a, b))


def stub(counts: dict, fail: set = frozenset()):
    """A clip() that draws counts[framing] pixels in the probe. The full
    render's bytes name the framing: png(1, index)."""
    order = [AOI, EXTENT, BIG]
    calls = []

    def clip(port, style, bbox, width):
        which = next(i for i, f in enumerate(order)
                     if near(bbox, thumbnail.frame(*f)))
        calls.append(which)
        if which in fail:
            raise OSError("timed out")
        if not style["sources"]:
            return png(0)                      # blank
        if "basemap" not in style["sources"]:
            return png(counts.get(which, 0))  # probe
        return png(1, 100 + which)             # the image itself
    return clip, calls


def written(dest: Path):
    if not dest.exists():
        return None
    return Image.open(dest).convert("RGB").getpixel((0, 0))[2] - 100


def run(rel, activation, counts, fail=frozenset()):
    with tempfile.TemporaryDirectory() as t:
        cpath, data, dest = setup(Path(t), rel, activation)
        thumbnail.clip, calls = stub(counts, fail)
        msg = thumbnail.render(cpath, data, 0, 256)
        return msg, written(dest), sorted(set(calls))


msg, img, calls = run("flood/emsr1/emsr1-built-up", "EMSR1", {0: 500, 1: 900, 2: 900})
check(msg == "" and img == 0 and calls == [0], "the AOI wins when it draws GOOD_DRAWN pixels")
msg, img, calls = run("flood/emsr1/emsr1-built-up", "EMSR1", {0: 50, 1: 300, 2: 100})
check(msg == "" and img == 1 and calls == [0, 1, 2], "otherwise the framing that draws most wins")
msg, img, calls = run("combined/built-up-damage", None, {1: 50, 2: 900})
check(msg == "" and img == 1 and 2 not in calls, "a combined collection never uses the largest feature")
msg, img, _ = run("flood/emsr1/emsr1-built-up", "EMSR1", {0: 3, 1: 3, 2: 3})
check(msg.startswith("emsr1-built-up: gate1=FAIL") and img is None,
      "no framing above MIN_DRAWN keeps the previous image")
msg, img, _ = run("flood/emsr1/emsr1-built-up", "EMSR1", {0: 100}, fail={1})
check(msg == "" and img == 0, "a render error on a later framing keeps the image that passed")
msg, img, _ = run("flood/emsr1/emsr1-built-up", "EMSR1", {}, fail={0})
check("render failed" in msg and img is None, "a render error with no image in hand is reported")

if failures:
    print(f"{len(failures)} failure(s)")
    raise SystemExit(1)
print("OK: thumbnail framing holds")
