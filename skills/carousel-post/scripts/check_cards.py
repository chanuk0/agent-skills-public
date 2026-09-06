#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical checks on a finished carousel draft.

    python check_cards.py <out folder>

Verifies template fidelity, card composition, image provenance, PNG dimensions, the two
export sets, caption structure, and -- the one people get wrong most often -- that the CTA on
the last card and the CTA in the caption are the same ask, spelled the same way.

Exit code 0 when everything passes, 1 otherwise.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from capture import png_size  # noqa: E402

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - older interpreters
        pass

TEMPLATES = Path(__file__).parent.parent / "templates"
CARD_SIZE = (1080, 1350)
TEMPLATE_MARKER = 'name="carousel-template"'

COVER = "card--cover"
CTA = {"card--cta-channel", "card--cta-comment", "card--cta-reply"}
BODY = {
    "card--photo", "card--official", "card--official-zoom", "card--checklist",
    "card--compare", "card--steps", "card--number", "card--caution", "card--myth",
}
ALLOWED = {COVER} | CTA | BODY
ORIGINS = {"shot", "stock", "official", "ai"}

CARD_RE = re.compile(r"card-(\d+)\.(?:html|png)$")
SECTION_RE = re.compile(r'<section\b[^>]*class="([^"]*)"', re.I)
FIGURE_RE = re.compile(r"<figure\b[^>]*>", re.I)
ORIGIN_RE = re.compile(r'data-photo-origin="([^"]*)"', re.I)
SRC_NOTE_RE = re.compile(r'data-photo-src="([^"]*)"', re.I)
INLINE_STYLE_RE = re.compile(r"<(?!!)[a-z][^>]*\sstyle=", re.I)
HIGHLIGHT_RE = re.compile(r'<span[^>]*class="[^"]*cta-highlight[^"]*"[^>]*>(.*?)</span>', re.I | re.S)
TAG_RE = re.compile(r"<[^>]+>")
HASHTAG_RE = re.compile(r"#\w+", re.UNICODE)


def number(path):
    match = CARD_RE.search(path.name)
    return int(match.group(1)) if match else 10_000


def text_of(html):
    return re.sub(r"\s+", " ", TAG_RE.sub(" ", html)).strip()


class Report:
    def __init__(self):
        self.rows = []

    def add(self, ok, label, detail=""):
        ok = bool(ok)
        self.rows.append((ok, label, detail))
        line = "  [%s] %s" % ("pass" if ok else "FAIL", label)
        if detail and not ok:
            line += "\n         %s" % detail
        print(line)

    def finish(self):
        bad = [r for r in self.rows if not r[0]]
        print("\n%d checks, %d failed" % (len(self.rows), len(bad)))
        return 1 if bad else 0


def check_template(out, report):
    shipped = TEMPLATES / "base.css"
    local = out / "cards" / "base.css"
    if not shipped.is_file():
        report.add(False, "bundled base.css is present", "missing: %s" % shipped)
        return
    if not local.is_file():
        report.add(False, "cards/base.css exists", "missing: %s" % local)
        return
    same = shipped.read_bytes() == local.read_bytes()
    report.add(same, "cards/base.css matches the template byte for byte",
               "copy templates/base.css over it without editing")


def check_cards(out, report):
    cards_dir = out / "cards"
    pages = sorted(cards_dir.glob("card-*.html"), key=number)
    if not pages:
        report.add(False, "card HTML exists", "nothing matching card-*.html in %s" % cards_dir)
        return [], []

    report.add(5 <= len(pages) <= 8, "card count is 5 to 8", "found %d" % len(pages))

    patterns, origins = [], []
    missing_marker, bad_pattern, inline, multi = [], [], [], []

    for page in pages:
        html = page.read_text(encoding="utf-8", errors="replace")
        if TEMPLATE_MARKER not in html:
            missing_marker.append(page.name)
        if "<style" in html.lower():
            inline.append(page.name + " (<style> block)")

        sections = SECTION_RE.findall(html)
        if len(sections) != 1:
            multi.append("%s has %d card sections" % (page.name, len(sections)))
            classes = sections[0] if sections else ""
        else:
            classes = sections[0]

        found = [c for c in classes.split() if c.startswith("card--")]
        pattern = found[0] if found else "(none)"
        patterns.append(pattern)
        if pattern not in ALLOWED:
            bad_pattern.append("%s -> %s" % (page.name, pattern))

        body_only = html[html.find("<section"):] if "<section" in html else html
        if INLINE_STYLE_RE.search(body_only):
            inline.append(page.name + " (inline style attribute)")

        for figure in FIGURE_RE.findall(html):
            if "class=" in figure and "photo" in figure:
                origin = ORIGIN_RE.search(figure)
                note = SRC_NOTE_RE.search(figure)
                origins.append((
                    page.name,
                    pattern,
                    origin.group(1) if origin else None,
                    (note.group(1).strip() if note else ""),
                ))

    report.add(not missing_marker, "every card carries the template marker",
               ", ".join(missing_marker))
    report.add(not multi, "every card file holds exactly one card section", "; ".join(multi))
    report.add(not bad_pattern, "every card uses a bundled pattern", "; ".join(bad_pattern))
    report.add(not inline, "no inline styles or extra <style> blocks", "; ".join(inline))

    report.add(patterns[0] == COVER, "first card is the cover",
               "got %s" % patterns[0])
    report.add(patterns[-1] in CTA, "last card is one of the three CTA patterns",
               "got %s" % patterns[-1])

    runs = []
    for index in range(2, len(patterns)):
        trio = patterns[index - 2:index + 1]
        if len(set(trio)) == 1 and trio[0] in BODY:
            runs.append("cards %d-%d are all %s" % (index - 1, index + 1, trio[0]))
    report.add(not runs, "no three identical body patterns in a row", "; ".join(runs))

    cautions = [p for p in patterns if p == "card--caution"]
    report.add(len(cautions) <= 1, "at most one caution card",
               "found %d" % len(cautions))

    return pages, origins


def check_images(origins, report):
    if not origins:
        report.add(True, "no photo figures to check")
        return

    unknown = ["%s -> %r" % (name, origin) for name, _, origin, _ in origins
               if origin not in ORIGINS]
    report.add(not unknown, "every photo figure declares a known origin",
               "allowed: %s | %s" % (", ".join(sorted(ORIGINS)), "; ".join(unknown)))

    unattributed = [name for name, _, _, note in origins if not note]
    report.add(not unattributed, "every photo figure records its source",
               "data-photo-src empty on: %s" % ", ".join(sorted(set(unattributed))))

    ai = [name for name, _, origin, _ in origins if origin == "ai"]
    report.add(len(ai) <= 1, "at most one AI image in the whole set",
               "found %d: %s" % (len(ai), ", ".join(ai)))

    ai_cover = [n for n, pattern, origin, _ in origins
                if origin == "ai" and pattern == COVER]
    ai_body = [n for n, pattern, origin, _ in origins
               if origin == "ai" and pattern != COVER]
    report.add(not (ai_cover and ai_body), "no AI body image when the cover is AI",
               "cover %s and body %s" % (ai_cover, ai_body))

    fake_official = ["%s -> %s" % (name, origin) for name, pattern, origin, _ in origins
                     if pattern in ("card--official", "card--official-zoom")
                     and origin != "official"]
    report.add(not fake_official, "official cards use real captures only",
               "; ".join(fake_official))


def check_pngs(out, report):
    cards_dir = out / "cards"
    pages = sorted(cards_dir.glob("card-*.html"), key=number)
    missing, wrong = [], []
    for page in pages:
        png = page.with_suffix(".png")
        if not png.is_file():
            missing.append(png.name)
            continue
        size = png_size(png)
        if size != CARD_SIZE:
            wrong.append("%s is %s" % (png.name, size))
    report.add(not missing, "every card has a PNG", ", ".join(missing))
    report.add(not wrong, "every card PNG is 1080x1350", "; ".join(wrong))


def check_sets(out, report):
    folder_a, folder_b = out / "A", out / "B"
    if not folder_a.is_dir() or not folder_b.is_dir():
        report.add(False, "A and B export sets exist", "run export_sets.py")
        return

    set_a = sorted(folder_a.glob("card-*.png"), key=number)
    set_b = sorted(folder_b.glob("card-*.png"), key=number)
    report.add(len(set_a) == len(set_b) and len(set_a) > 0,
               "both sets hold the same number of cards",
               "A has %d, B has %d" % (len(set_a), len(set_b)))
    if not set_a or len(set_a) != len(set_b):
        return

    stray = [p.name for folder in (folder_a, folder_b)
             for p in folder.iterdir() if not CARD_RE.search(p.name)]
    report.add(not stray, "the export folders hold card PNGs only", ", ".join(stray))

    report.add(set_a[0].read_bytes() != set_b[0].read_bytes(),
               "the two covers actually differ",
               "A/card-01.png and B/card-01.png are identical")

    differing = [a.name for a, b in zip(set_a, set_b)
                 if number(a) != 1 and a.read_bytes() != b.read_bytes()]
    report.add(not differing, "everything after the cover is byte-identical",
               ", ".join(differing))


def check_caption(out, patterns_last_card_html, report):
    caption_file = out / "caption.md"
    if not caption_file.is_file():
        report.add(False, "caption.md exists", "missing: %s" % caption_file)
        return

    raw = caption_file.read_text(encoding="utf-8", errors="replace")
    for heading in ("## Caption plan", "## Caption", "## Link and delivery"):
        report.add(heading in raw, "caption.md has the %r section" % heading)

    match = re.search(r"^## Caption\s*$(.*?)(?=^## |\Z)", raw, re.M | re.S)
    body = match.group(1).strip() if match else ""
    report.add(bool(body), "the Caption section is not empty")
    if not body:
        return

    first_line = body.splitlines()[0].strip()
    report.add(len(first_line) <= 70, "first line is 70 characters or fewer",
               "%d characters -- it gets truncated before 'more'" % len(first_line))

    tags = HASHTAG_RE.findall(body)
    report.add(8 <= len(tags) <= 15, "8 to 15 hashtags", "found %d" % len(tags))

    if patterns_last_card_html is None:
        return

    last_html = patterns_last_card_html
    if "card--cta-comment" in last_html:
        keywords = [text_of(k) for k in HIGHLIGHT_RE.findall(last_html)]
        keywords = [k for k in keywords if k]
        missing = [k for k in keywords if k not in body]
        report.add(keywords and not missing,
                   "the caption repeats the card's comment keyword exactly",
                   "card says %s, caption does not contain it" % keywords)
    elif "card--cta-reply" in last_html:
        report.add("comment" in body.lower(),
                   "the caption asks for the comment the card asks for")
    elif "card--cta-channel" in last_html:
        report.add(any(word in body.lower() for word in ("save", "follow")),
                   "the caption carries the save or follow ask")


def main():
    ap = argparse.ArgumentParser(description="Check a finished carousel draft.")
    ap.add_argument("out", type=Path, help="the draft folder")
    args = ap.parse_args()

    out = args.out
    if not out.is_dir():
        print("[fail] no such folder: %s" % out)
        return 1

    report = Report()

    print("template")
    check_template(out, report)

    print("\ncards")
    pages, origins = check_cards(out, report)

    print("\nimages")
    check_images(origins, report)

    print("\npngs")
    check_pngs(out, report)

    print("\nexport sets")
    check_sets(out, report)

    print("\ncaption")
    last_html = pages[-1].read_text(encoding="utf-8", errors="replace") if pages else None
    check_caption(out, last_html, report)

    code = report.finish()
    if code:
        print("Fix and rerun. Do not report `passed` for a run that failed.")
    else:
        print("Mechanical checks only. Now do the eye-check in references/design.md.")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
