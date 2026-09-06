#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a numbered two-column contact sheet from the card PNGs.

Renders an HTML grid and screenshots it with the same headless browser capture.py uses, so
the whole pack stays dependency-free -- no imaging library required.

    python make_preview.py <cards folder>
    python make_preview.py <cards folder> --cover cover-a-preview.png --output preview-a.png

--cover swaps in a different first card without touching cards/card-01.png, which is how the
two cover options get compared before the user picks one.
"""

from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from capture import find_browser, png_size, shoot  # noqa: E402

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - older interpreters
        pass

CARD_RE = re.compile(r"card-(\d+)\.png$")

COLUMNS = 2
CARD_W, CARD_H = 420, 525
LABEL_H = 42
GAP = 28
MARGIN = 36
GROUND = "#101826"
BADGE = "#C8FF3D"


def card_number(path):
    match = CARD_RE.search(path.name)
    return int(match.group(1)) if match else 10_000


def build_html(cards, out_html, width, height):
    rows = []
    for index, card in enumerate(cards, 1):
        rows.append(
            '<figure class="cell">'
            '<figcaption class="badge">%02d</figcaption>'
            '<img src="%s" alt="card %d">'
            "</figure>" % (index, card.resolve().as_uri(), index)
        )

    html = """<!doctype html>
<html><head><meta charset="utf-8"><style>
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; width: %(w)dpx; height: %(h)dpx;
               background: %(ground)s; overflow: hidden; }
  .sheet { display: grid; grid-template-columns: repeat(%(cols)d, %(cw)dpx);
           gap: %(gap)dpx; padding: %(margin)dpx; }
  .cell { position: relative; margin: 0; padding-top: %(label)dpx; }
  .cell img { display: block; width: %(cw)dpx; height: %(ch)dpx; object-fit: cover; }
  .badge { position: absolute; top: 0; left: 0; width: 52px; height: 32px;
           border-radius: 8px; background: %(badge)s; color: %(ground)s;
           font: 700 20px/32px ui-monospace, Menlo, Consolas, monospace;
           text-align: center; }
</style></head><body><div class="sheet">
%(cells)s
</div></body></html>
""" % {
        "w": width, "h": height, "cols": COLUMNS, "cw": CARD_W, "ch": CARD_H,
        "gap": GAP, "margin": MARGIN, "label": LABEL_H,
        "ground": GROUND, "badge": BADGE, "cells": "\n".join(rows),
    }
    out_html.write_text(html, encoding="utf-8")


def build_preview(cards_dir, output, cover=None, chrome=None):
    cards = sorted(cards_dir.glob("card-*.png"), key=card_number)
    if not cards:
        raise SystemExit("[fail] no card PNGs in %s" % cards_dir)

    if cover is not None:
        if not cover.is_file():
            raise SystemExit("[fail] cover PNG not found: %s" % cover)
        cards = [cover] + [c for c in cards if card_number(c) != 1]

    bad = [(c.name, png_size(c)) for c in cards if png_size(c) is None]
    if bad:
        raise SystemExit("[fail] not readable as PNG: %s" % ", ".join(n for n, _ in bad))

    rows = (len(cards) + COLUMNS - 1) // COLUMNS
    width = MARGIN * 2 + COLUMNS * CARD_W + (COLUMNS - 1) * GAP
    height = MARGIN * 2 + rows * (CARD_H + LABEL_H) + (rows - 1) * GAP

    output.parent.mkdir(parents=True, exist_ok=True)
    browser = find_browser(chrome)

    with tempfile.TemporaryDirectory(prefix="carousel-preview-") as tmp:
        sheet = Path(tmp) / "sheet.html"
        build_html(cards, sheet, width, height)
        error = shoot(browser, sheet, output, width, height, 4000)
    if error:
        raise SystemExit("[fail] preview capture failed: %s" % error)

    print("preview: %s (%dx%d, %d cards)" % (output, width, height, len(cards)))


def main():
    ap = argparse.ArgumentParser(description="Contact sheet from card PNGs.")
    ap.add_argument("cards_dir", type=Path)
    ap.add_argument("--output", type=Path)
    ap.add_argument("--cover", type=Path,
                    help="a 1080x1350 cover PNG to use instead of card-01.png")
    ap.add_argument("--chrome", default=None, help="path to the browser binary")
    args = ap.parse_args()

    output = args.output or args.cards_dir.parent / "preview.png"
    build_preview(args.cards_dir, output, args.cover, args.chrome)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
