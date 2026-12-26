#!/usr/bin/env python3
"""Validate the NoraDraw catalog and (re)generate thumbnails.

Checks, for every page in catalog.json:
  * pages/<id>.png and thumbs/<id>.png exist
  * the page is exactly the size recorded in catalog.json (NoraDraw line art is 768x768)
  * every pixel is pure black (outline) or pure white (interior)
  * 4-connected regions, using NoraDraw's rule (a pixel is ink when red < 185),
    include 8-120 main fillable regions and no tiny broken slivers

Usage:
  python3 scripts/validate_catalog.py            # validate
  python3 scripts/validate_catalog.py --thumbs   # rebuild thumbs/<id>.png, then validate
"""
import argparse
import json
import sys
from collections import deque
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
THUMB = 320
INK_RED = 185          # Sheet.kt: Color.red(pixels[it]) < 185 is ink
MAIN_MIN_AREA = 12     # px at 768x768; smaller enclosed pockets are broken leaks
MIN_MAIN = 8
MAX_MAIN = 120
MAX_SLIVERS = 0


def regions(im: Image.Image):
    rgb = im.convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    labels = [-1] * (w * h)
    for y in range(h):
        for x in range(w):
            if px[x, y][0] < INK_RED:
                labels[y * w + x] = 0
    sizes = []
    touches_border = []
    for start in range(w * h):
        if labels[start] != -1:
            continue
        label = len(sizes) + 1
        q = deque([start])
        labels[start] = label
        size = 0
        border = False
        while q:
            at = q.popleft()
            size += 1
            x, y = at % w, at // w
            if x == 0 or y == 0 or x == w - 1 or y == h - 1:
                border = True
            for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if 0 <= nx < w and 0 <= ny < h:
                    j = ny * w + nx
                    if labels[j] == -1:
                        labels[j] = label
                        q.append(j)
        sizes.append(size)
        touches_border.append(border)
    return sizes, touches_border


def pure_bw(im: Image.Image):
    colors = im.convert("RGB").getcolors(maxcolors=1_000_000) or []
    bad = [c for _, c in colors if c not in ((0, 0, 0), (255, 255, 255))]
    return not bad, len(bad)


def make_thumb(src: Path, dest: Path):
    im = Image.open(src).convert("RGB")
    im.thumbnail((THUMB, THUMB), Image.LANCZOS)
    # Keep thumbnails strictly black and white so they stay small and crisp.
    im = im.point(lambda v: 0 if v < 160 else 255)
    im = im.convert("1", dither=Image.Dither.NONE)
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, optimize=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--thumbs", action="store_true", help="regenerate thumbs/<id>.png before validating")
    args = ap.parse_args()

    catalog = json.loads((ROOT / "catalog.json").read_text())
    errors = []
    if catalog.get("version") != 1:
        errors.append("catalog.json version must be 1")
    pages = catalog.get("pages") or []
    ids = [p.get("id") for p in pages]
    if len(ids) != len(set(ids)):
        errors.append("duplicate page ids")
    themes = {t["id"] for t in catalog.get("themes", [])}

    print(f"{'id':24} {'size':10} {'regions':>7} {'main':>5} {'leaks':>7}  result")
    for page in pages:
        pid = page["id"]
        img_path = ROOT / page["image"]
        thumb_path = ROOT / page["thumb"]
        row_errors = []
        if page.get("theme") not in themes:
            row_errors.append(f"unknown theme {page.get('theme')}")
        if page.get("license") != "CC0-1.0":
            row_errors.append("license must be CC0-1.0")
        if not img_path.is_file():
            errors.append(f"{pid}: missing {page['image']}")
            print(f"{pid:24} MISSING")
            continue
        if args.thumbs:
            make_thumb(img_path, thumb_path)
        if not thumb_path.is_file():
            row_errors.append(f"missing {page['thumb']}")
        else:
            tw, th = Image.open(thumb_path).size
            if max(tw, th) != THUMB:
                row_errors.append(f"thumbnail long side is {max(tw, th)}, expected {THUMB}")

        im = Image.open(img_path)
        w, h = im.size
        if (w, h) != (page.get("width"), page.get("height")):
            row_errors.append(f"size {w}x{h} != catalog {page.get('width')}x{page.get('height')}")
        ok_bw, nbad = pure_bw(im)
        if not ok_bw:
            row_errors.append(f"{nbad} colors other than pure black and white")

        sizes, border = regions(im)
        enclosed = [s for s, b in zip(sizes, border) if not b]
        main = [s for s in enclosed if s >= MAIN_MIN_AREA]
        slivers = [s for s in enclosed if s < MAIN_MIN_AREA]
        # Background pieces that touch the border also count as fillable areas.
        border_main = [s for s, b in zip(sizes, border) if b and s >= MAIN_MIN_AREA]
        fillable = len(main) + len(border_main)
        if not (MIN_MAIN <= fillable <= MAX_MAIN):
            row_errors.append(f"{fillable} main fillable regions, expected {MIN_MAIN}-{MAX_MAIN}")
        if len(slivers) > MAX_SLIVERS:
            row_errors.append(f"{len(slivers)} tiny broken leaks under {MAIN_MIN_AREA} px (max {MAX_SLIVERS})")

        status = "PASS" if not row_errors else "FAIL: " + "; ".join(row_errors)
        print(f"{pid:24} {w}x{h:<6} {len(sizes):7} {fillable:5} {len(slivers):7}  {status}")
        errors.extend(f"{pid}: {e}" for e in row_errors)

    if errors:
        print("\nFAILED")
        for e in errors:
            print(" -", e)
        return 1
    print(f"\nAll {len(pages)} templates passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
