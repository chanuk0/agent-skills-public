#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build two ready-to-post sets -- cover A and cover B over identical body cards.

    python export_sets.py <out folder>

Writes <out>/A/ and <out>/B/, each holding nothing but numbered card PNGs, so either folder
can be shared or opened and uploaded directly.

It refuses to finish when:
  - a card or a cover is not 1080x1350
  - the two covers are byte-identical (then there is nothing to choose between)
  - anything after the cover differs between the two sets

That last check is the point of the script. Comparing two cover options only works if
everything else is provably the same; a body card edited between the two exports invalidates
the comparison, and it is not something you can catch by eye.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from capture import png_size  # noqa: E402

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - older interpreters
        pass

CARD_RE = re.compile(r"card-(\d+)\.png$")
CARD_SIZE = (1080, 1350)


def card_number(path):
    match = CARD_RE.search(path.name)
    return int(match.group(1)) if match else 10_000


def fail(message):
    print("[fail] %s" % message)
    raise SystemExit(1)


def check_size(path, label, problems):
    size = png_size(path)
    if size is None:
        problems.append("%s is not a readable PNG: %s" % (label, path.name))
    elif size != CARD_SIZE:
        problems.append("%s is %dx%d, expected %dx%d: %s"
                        % (label, size[0], size[1], CARD_SIZE[0], CARD_SIZE[1], path.name))


def export(out, cover_a, cover_b):
    cards_dir = out / "cards"
    if not cards_dir.is_dir():
        fail("no cards folder at %s" % cards_dir)

    cards = sorted(cards_dir.glob("card-*.png"), key=card_number)
    if not cards:
        fail("no card PNGs in %s -- run capture.py first" % cards_dir)
    if not 5 <= len(cards) <= 8:
        fail("%d cards -- a set is 5 to 8" % len(cards))

    for path in (cover_a, cover_b):
        if not path.is_file():
            fail("cover not found: %s" % path)

    problems = []
    for card in cards:
        check_size(card, "card", problems)
    check_size(cover_a, "cover A", problems)
    check_size(cover_b, "cover B", problems)
    if problems:
        for line in problems:
            print("[fail] %s" % line)
        raise SystemExit(1)

    if cover_a.read_bytes() == cover_b.read_bytes():
        fail("cover A and cover B are identical -- there is nothing for the user to choose")

    body = [c for c in cards if card_number(c) != 1]

    written = {}
    for letter, cover in (("A", cover_a), ("B", cover_b)):
        folder = out / letter
        if folder.exists():
            shutil.rmtree(folder)
        folder.mkdir(parents=True)

        shutil.copyfile(cover, folder / "card-01.png")
        for index, card in enumerate(body, 2):
            shutil.copyfile(card, folder / ("card-%02d.png" % index))
        written[letter] = sorted(folder.glob("card-*.png"), key=card_number)

    names_a = [p.name for p in written["A"]]
    names_b = [p.name for p in written["B"]]
    if names_a != names_b:
        fail("the two sets do not hold the same filenames")

    differing = [
        a.name for a, b in zip(written["A"], written["B"])
        if card_number(a) != 1 and a.read_bytes() != b.read_bytes()
    ]
    if differing:
        fail("these cards differ between A and B: %s" % ", ".join(differing))

    print("A: %s  (%d cards)" % (out / "A", len(written["A"])))
    print("B: %s  (%d cards)" % (out / "B", len(written["B"])))
    print("covers differ, every card after the cover is byte-identical")
    print("\nGive the user both folder paths along with the two preview links.")
    print("Keep both folders after they choose -- they may want to swap covers later.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Export the A and B card sets.")
    ap.add_argument("out", type=Path, help="the draft folder holding cards/")
    ap.add_argument("--cover-a", type=Path, default=None)
    ap.add_argument("--cover-b", type=Path, default=None)
    args = ap.parse_args()

    candidates = args.out / "cover-candidates"
    cover_a = args.cover_a or candidates / "cover-a-preview.png"
    cover_b = args.cover_b or candidates / "cover-b-preview.png"
    return export(args.out, cover_a, cover_b)


if __name__ == "__main__":
    raise SystemExit(main())
