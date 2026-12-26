#!/usr/bin/env python3
"""Contact sheets of the thumbnails, for the visual review (Gate 2).

    python3 tools/contact_sheet.py --data-dir DIR --out SHEETDIR [--per-sheet 48]

Writes SHEETDIR/sheet-NN.png, 8 thumbnails a row at 300 x 200, each with its
collection id, in catalog order. Open each sheet and look at every image.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    from PIL import Image, ImageDraw
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--per-sheet", type=int, default=48)
    a = ap.parse_args()
    thumbs = sorted(a.data_dir.rglob("thumbnail.png"))
    a.out.mkdir(parents=True, exist_ok=True)
    W, H, cols = 300, 200, 8
    for s in range(0, len(thumbs), a.per_sheet):
        batch = thumbs[s:s + a.per_sheet]
        rows = (len(batch) + cols - 1) // cols
        sheet = Image.new("RGB", (W * cols, (H + 14) * rows), "white")
        d = ImageDraw.Draw(sheet)
        for i, t in enumerate(batch):
            im = Image.open(t).convert("RGB")
            im.thumbnail((W, H))
            x, y = (i % cols) * W, (i // cols) * (H + 14)
            sheet.paste(im, (x, y + 14))
            d.text((x + 2, y), t.parent.name[:48], fill="black")
        sheet.save(a.out / f"sheet-{s // a.per_sheet:02d}.png")
    print(f"{len(thumbs)} thumbnails on {(len(thumbs) + a.per_sheet - 1) // a.per_sheet} sheets in {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
