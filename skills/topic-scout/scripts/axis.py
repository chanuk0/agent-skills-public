#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pick today's beats by a fixed rotation and print their sources.

If a person (or a model) picks the beat each day, you are mining one vein within a week.
This derives the pick deterministically from the date, so the rotation is forced. No state
file is kept, which means any machine running this on the same date gets the same answer.

The beat list and the sources both come from ../references/beats.md. This script keeps no
copy of its own -- edit that file and the rotation follows.

Usage:
    python axis.py --today
    python axis.py --date 2026-09-01
    python axis.py --days 14              # preview the rotation
    python axis.py --beat "Funding and grants"
    python axis.py --list                 # every beat this file knows about
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - older interpreters
        pass

BEATS_FILE = Path(__file__).resolve().parent.parent / "references" / "beats.md"

# Day 0 of the rotation. Changing this reshuffles which beat lands on which date.
EPOCH = dt.date(2026, 1, 1)

TIER_HEADING = re.compile(r"^##\s+Tier\s+([A-Z])\s*\(base\s+(\d+)\)", re.I)
BEAT_HEADING = re.compile(r"^###\s+(.+?)\s*$")
TABLE_ROW = re.compile(r"^\|(.+)\|\s*$")
NOTE_LINE = re.compile(r"^>\s?(.*)$")
SEPARATOR_CELL = re.compile(r"^:?-{2,}:?$")


class Beat:
    __slots__ = ("name", "tier", "base", "sources", "note")

    def __init__(self, name, tier, base):
        self.name = name
        self.tier = tier
        self.base = base
        self.sources = []
        self.note = []


def parse(path=BEATS_FILE):
    """Read beats.md into ordered {beat name: Beat}.

    Two table shapes are accepted, because the bottom tier usually lists several
    one-source beats in a single table rather than giving each its own heading:

        | Source | Type | URL |            <- 3 columns, belongs to the enclosing ###
        | Beat | Source | Type | URL |      <- 4 columns, names its own beat
    """
    if not path.exists():
        raise SystemExit("[fail] beats file not found: %s" % path)

    beats = {}
    tier, base, current = None, None, None

    for line in path.read_text(encoding="utf-8").splitlines():
        heading = TIER_HEADING.match(line)
        if heading:
            tier, base, current = heading.group(1).upper(), int(heading.group(2)), None
            continue

        heading = BEAT_HEADING.match(line)
        if heading and tier:
            name = heading.group(1).strip()
            current = beats.setdefault(name, Beat(name, tier, base))
            continue

        note = NOTE_LINE.match(line)
        if note and current is not None:
            text = note.group(1).strip()
            if text:
                current.note.append(text)
            continue

        row = TABLE_ROW.match(line)
        if not row or tier is None:
            continue

        cells = [c.strip() for c in row.group(1).split("|")]
        if not cells or any(SEPARATOR_CELL.match(c) for c in cells):
            continue
        if cells[0].lower() in ("source", "beat"):  # header row
            continue

        if len(cells) >= 4:
            owner = beats.setdefault(cells[0], Beat(cells[0], tier, base))
            owner.sources.append(tuple(cells[1:4]))
        elif len(cells) == 3 and current is not None:
            current.sources.append(tuple(cells))

    if not beats:
        raise SystemExit("[fail] no beats parsed from %s -- check the heading format" % path)
    return beats


def by_tier(beats, letter):
    return [b for b in beats.values() if b.tier == letter]


def picks(day, beats):
    """Three beats for the day: one from A, one from B, then A and C alternating.

    Tier A carries the extra slot because it holds the beats that measured best. If a tier
    is empty the slot falls back to a tier that is not, so a half-filled beats.md still
    produces a usable run.
    """
    index = (day - EPOCH).days
    tiers = dict((letter, by_tier(beats, letter)) for letter in ("A", "B", "C"))
    fallback = tiers["A"] or tiers["B"] or tiers["C"] or list(beats.values())

    def take(letter, offset):
        pool = tiers[letter] or fallback
        return pool[offset % len(pool)]

    chosen = [take("A", index), take("B", index)]
    chosen.append(take("C", index // 2) if index % 2 else take("A", index + 1))

    # The same beat twice adds nothing; walk tier A forward until the third slot differs.
    seen = set(b.name for b in chosen[:2])
    if chosen[2].name in seen:
        pool = tiers["A"] or fallback
        for step in range(1, len(pool) + 1):
            alt = pool[(index + 1 + step) % len(pool)]
            if alt.name not in seen:
                chosen[2] = alt
                break
    return chosen


def show(beat):
    print("\n[%s] %s  (base %d)" % (beat.tier, beat.name, beat.base))
    for line in beat.note:
        print("  ! %s" % line)
    if not beat.sources:
        print("  no sources -- add them in references/beats.md")
    for name, kind, url in beat.sources:
        print("  - [%s] %s" % (kind, name))
        print("      %s" % url)


def main():
    ap = argparse.ArgumentParser(description="Pick today's beats and print their sources.")
    ap.add_argument("--today", action="store_true", help="beats for today (default)")
    ap.add_argument("--date", help="beats for a given ISO date")
    ap.add_argument("--days", type=int, help="preview the rotation for N days")
    ap.add_argument("--beat", help="show one beat's sources, ignoring the rotation")
    ap.add_argument("--list", action="store_true", help="list every beat and its tier")
    args = ap.parse_args()

    beats = parse()

    if args.list:
        print("%d beats in %s\n" % (len(beats), BEATS_FILE.name))
        for beat in beats.values():
            print("  [%s] base %3d  %s  (%d sources)"
                  % (beat.tier, beat.base, beat.name, len(beat.sources)))
        return 0

    if args.beat:
        match = beats.get(args.beat)
        if match is None:
            lowered = dict((name.lower(), b) for name, b in beats.items())
            match = lowered.get(args.beat.lower())
        if match is None:
            print("unknown beat: %s" % args.beat)
            print("known beats: " + ", ".join(beats))
            return 1
        show(match)
        return 0

    if args.days:
        start = dt.date.today()
        print("rotation preview, %d days\n" % args.days)
        for step in range(args.days):
            day = start + dt.timedelta(days=step)
            print("%s  %s" % (day, "  |  ".join(b.name for b in picks(day, beats))))
        return 0

    day = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    print("scout beats -- %s" % day)
    print("Mine these three only. Do not swap unless the user names a beat.")
    for beat in picks(day, beats):
        show(beat)
    print("\nNext: gather 3-5 candidates per beat, then run the SKILL.md step 4 filters.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
