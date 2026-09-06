#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check whether candidate topics already exist in your tracker or production queue.

As long as this runs daily, re-suggesting something is the most common accident. Eyeballing
the list fails in both directions: you read "September grant round 1" and "September grant
round 2" as the same thing, and you read the same topic written with different spacing as
new. So the verdict is pinned to a script.

Two layers:

  1. Name similarity -- with dates (year, month, round number) stripped out. If the rest
     matches but only the date differs, that is the next round of a recurring thing, and it
     survives as `similar` rather than being dropped.

  2. Rare-anchor sharing -- the same program often appears under two names that barely
     overlap character by character. So tokens that occur in only a handful of existing
     rows are treated as anchors (they behave like program names), and sharing one lifts a
     candidate to at least `similar`.

     Anchors do collide by accident, so an anchor alone never promotes to `duplicate`
     (dropped) -- it stops at `similar` (kept). A false positive costs one extra line of
     writing; a miss costs a duplicate post.

Usage:
    python dedup.py --existing existing.json "candidate one" "candidate two"
    python dedup.py --existing existing.json --candidates candidates.json
    python dedup.py --existing existing.json --candidates -  < candidates.json

existing.json is a JSON array of strings, or of objects carrying a "name", "title" or
"Name" key. Pull every row from BOTH lists regardless of status.

Optional: --synonyms synonyms.json maps regex -> replacement, applied before comparison,
to fold different names for the same thing together. Example file:

    {"e-?mail|electronic mail": "email", "uni|university|college": "university"}
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - older interpreters
        pass

DUPLICATE_AT = 0.80
SIMILAR_AT = 0.55

# Year, month name or number, "round 2", "part 3" -- anything that marks an edition.
DATEISH = re.compile(
    r"(20\d{2}|"
    r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\b|"
    r"\b(?:round|part|vol|no|wave|batch|phase)\s*\.?\s*\d+\b|"
    r"\b\d{1,2}\s*(?:st|nd|rd|th)\b)",
    re.I,
)
PUNCT = re.compile(r"[\s\-_/,.()\[\]{}!?~:;'\"+*%&#|]+")

# Tokens appearing in more than this many existing rows are too common to be anchors.
ANCHOR_MAX_DOC_FREQ = 3
# A two-character token is too common in any language to identify a program.
ANCHOR_MIN_LEN = 3


def load_synonyms(path):
    if not path:
        return []
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [(re.compile(pattern, re.I), repl) for pattern, repl in data.items()]


def normalize(text, synonyms, drop_dates=False):
    """Flatten a name for comparison. Returns (flattened, set of date markers found)."""
    lowered = (text or "").lower()
    dates = set(m.group(0).replace(" ", "") for m in DATEISH.finditer(lowered))
    if drop_dates:
        lowered = DATEISH.sub(" ", lowered)
    for pattern, repl in synonyms:
        lowered = pattern.sub(repl, lowered)
    return PUNCT.sub("", lowered), dates


def grams(text):
    """Word tokens for spaced scripts, 2-grams for scripts written without spaces."""
    words = set(re.findall(r"[a-z0-9]+", text))
    unspaced = re.sub(r"[a-z0-9]+", "", text)
    return words | set(unspaced[i:i + 2] for i in range(len(unspaced) - 1))


def anchors(text):
    """Tokens long enough to act as a program name."""
    words = set(w for w in re.findall(r"[a-z0-9]+", text) if len(w) >= ANCHOR_MIN_LEN)
    unspaced = re.sub(r"[a-z0-9]+", "", text)
    return words | set(unspaced[i:i + 3] for i in range(len(unspaced) - 2))


def similarity(left, right):
    left_grams, right_grams = grams(left), grams(right)
    union = left_grams | right_grams
    jaccard = len(left_grams & right_grams) / len(union) if union else 0.0
    return max(jaccard, difflib.SequenceMatcher(None, left, right).ratio())


def load_names(path):
    raw = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
    names = []
    for item in json.loads(raw):
        if isinstance(item, str):
            names.append(item)
        elif isinstance(item, dict):
            value = item.get("name") or item.get("title") or item.get("Name")
            if value:
                names.append(str(value))
    return names


def main():
    ap = argparse.ArgumentParser(description="Duplicate check for scouted topics.")
    ap.add_argument("--existing", required=True,
                    help="JSON of existing names (tracker + production queue combined)")
    ap.add_argument("--candidates", help="JSON of candidate names. '-' reads stdin")
    ap.add_argument("--synonyms", help="optional JSON mapping regex -> replacement")
    ap.add_argument("names", nargs="*", help="candidates passed directly as arguments")
    args = ap.parse_args()

    synonyms = load_synonyms(args.synonyms)
    existing = load_names(args.existing)
    candidates = load_names(args.candidates) if args.candidates else list(args.names)
    if not candidates:
        print("no candidates given")
        return 1

    blanks = 0
    prepared = []
    for name in existing:
        if not name.strip():
            blanks += 1
            continue
        flat, _ = normalize(name, synonyms)
        prepared.append((name, flat, normalize(name, synonyms, True), anchors(flat)))

    if not prepared:
        print("no existing names to compare against -- every candidate is new by default")

    # Document frequency: a token in many rows is a common word, not a program name.
    doc_freq = {}
    for _, _, _, anchor_set in prepared:
        for token in anchor_set:
            doc_freq[token] = doc_freq.get(token, 0) + 1
    rare = set(t for t, n in doc_freq.items() if n <= ANCHOR_MAX_DOC_FREQ)

    print("comparing %d candidates against %d existing names (%d blank rows skipped)\n"
          % (len(candidates), len(prepared), blanks))

    tally = {"duplicate": 0, "similar": 0, "new": 0}
    for candidate in candidates:
        flat, _ = normalize(candidate, synonyms)
        flat_nodate, cand_dates = normalize(candidate, synonyms, True)
        cand_anchors = anchors(flat) & rare

        best = None
        for original, ex_flat, (ex_nodate, ex_dates), ex_anchors in prepared:
            score = max(similarity(flat, ex_flat), similarity(flat_nodate, ex_nodate))
            shared = cand_anchors & ex_anchors
            if shared and score < SIMILAR_AT:
                score = SIMILAR_AT  # anchor sharing lifts to `similar`, never to `duplicate`
            nodate_score = similarity(flat_nodate, ex_nodate)
            if best is None or score > best[0]:
                best = (score, original, nodate_score, ex_dates, shared)

        if best is None:
            tally["new"] += 1
            print("[new] %s" % candidate)
            continue

        score, original, nodate_score, ex_dates, shared = best
        if (score >= DUPLICATE_AT and nodate_score >= DUPLICATE_AT
                and cand_dates != ex_dates and (cand_dates or ex_dates)):
            verdict = "similar"
            why = "different edition (%s vs %s) -- keep it" % (
                "+".join(sorted(cand_dates)) or "none",
                "+".join(sorted(ex_dates)) or "none",
            )
        elif score >= DUPLICATE_AT:
            verdict, why = "duplicate", "drop it"
        elif score >= SIMILAR_AT:
            tag = "same program by another name (anchor %s) -- " % "+".join(sorted(shared)) if shared else ""
            verdict = "similar"
            why = tag + "record what it is similar to, then keep it"
        else:
            verdict, why = "new", ""

        tally[verdict] += 1
        print("[%s] %s" % (verdict, candidate))
        if verdict != "new":
            print("      vs %s  (match %.2f) %s" % (original, score, why))

    print("\n" + "  ".join("%s %d" % (k, n) for k, n in tally.items()))
    print("Drop duplicates. For `similar`, write what it resembles in the dedup field.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
