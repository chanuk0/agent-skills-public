#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical checks on a blog post before it goes anywhere.

Deliberately narrow: this only looks at what a script can actually verify -- markup,
structure, field formats, image dimensions, and the presence of required instructions in a
handoff prompt. It cannot tell you whether the post is any good. The skill says so, so that
a pass here is never mistaken for a pass overall.

Usage:
    python check_post.py post.html --pattern howto --title "..." --keywords "a,b,c"
    python check_post.py post.html --pattern howto --title "..." --slug my-post \\
        --featured my-post-featured.png --handoff handoff.txt
    cat post.html | python check_post.py - --pattern comparison --title "..."

Exit code 0 when every check passes, 1 when any fails.
"""

from __future__ import annotations

import argparse
import re
import struct
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - older interpreters
        pass

PATTERNS = {
    "single-benefit", "multi-benefit", "comparison",
    "howto", "policy-change", "explainer",
}

MODULES = {
    "headline-number-audit", "scenario-decision", "now-vs-later",
    "stacked-calculation", "counterexample",
}

# Left in a draft by accident more often than anything else.
PLACEHOLDERS = [
    "lorem ipsum", "todo", "tbd", "xxx", "[insert", "[fill", "[your ",
    "placeholder", "sample text",
]

# Must never appear in a body or a handoff prompt unless the user asked for it.
NOINDEX = ["noindex", "no-index", "no index", "nofollow, noindex", "exclude from search"]

# A handoff prompt that loses one of these loses a publishing guarantee with it.
HANDOFF_REQUIRED = [
    ("draft", "save as a draft instruction"),
    ("slug", "slug instruction"),
    ("h1", "no-H1-in-body instruction"),
    ("lead image", "lead image instruction"),
    ("report", "reporting instruction"),
]

FEATURED_RATIO = 16 / 9
FEATURED_RATIO_TOLERANCE = 0.005     # 0.5%: rounding like 1672x941 still passes
FEATURED_MIN_WIDTH = 1600
FEATURED_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*-featured\.png$")
FEATURED_RAW_NAME = re.compile(r"^(exec-|image|download|untitled|screenshot|thumbnail)", re.I)

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

TAG = re.compile(r"<[^>]+>")
NUMBER_PROMISE = re.compile(r"\b(\d{1,2})\s*(?:things|ways|steps|reasons|tips|points|items)\b", re.I)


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

    def failed(self):
        return [r for r in self.rows if not r[0]]

    def render(self):
        bad = self.failed()
        print("\n%d checks, %d failed" % (len(self.rows), len(bad)))
        return 1 if bad else 0


def strip_tags(html):
    return TAG.sub(" ", html)


def read_png_size(path):
    """Width and height straight out of the PNG IHDR chunk. No Pillow required."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def check_body(html, pattern, title, keywords, report):
    lowered = html.lower()
    text = strip_tags(html)

    report.add(pattern in PATTERNS, "primary pattern is a known name",
               "" if pattern in PATTERNS else "got %r, expected one of: %s"
               % (pattern, ", ".join(sorted(PATTERNS))))

    report.add("<h1" not in lowered, "no <h1> in the body",
               "the CMS title field emits the H1")

    lists = re.findall(r"<(ul|ol)\b[^>]*>", lowered)
    unclassed = [m for m in re.finditer(r"<(?:ul|ol)\b(?![^>]*class=)[^>]*>", lowered)]
    report.add(not unclassed, "every list carries a class",
               "%d list(s) with no class attribute" % len(unclassed) if unclassed else "")

    toc_heading = re.search(r"<h[23][^>]*>\s*(table of contents|contents)\s*<", lowered)
    toc_nav = "<nav" in lowered
    report.add(not (toc_heading or toc_nav), "no manual table of contents",
               "the site generates one from the headings")

    wide = []
    for table in re.findall(r"<table\b.*?</table>", html, re.S | re.I):
        first_row = re.search(r"<tr\b.*?</tr>", table, re.S | re.I)
        if not first_row:
            continue
        columns = len(re.findall(r"<t[hd]\b", first_row.group(0), re.I))
        if columns > 3:
            wide.append(columns)
    report.add(not wide, "tables are 3 columns or fewer",
               "found %s -- these scroll sideways on a phone" % wide if wide else "")

    for tag in ("<hr", "<script", "<iframe"):
        report.add(tag not in lowered, "no %s>" % tag)

    figures_without_src = re.findall(r"<figure\b(?:(?!</figure>).)*?</figure>", html, re.S | re.I)
    broken = [f for f in figures_without_src if "src=" not in f.lower()]
    report.add(not broken, "every <figure> has an image source",
               "%d figure(s) with no src -- move them to the image plan" % len(broken)
               if broken else "")

    found = [p for p in PLACEHOLDERS if p in lowered]
    report.add(not found, "no placeholder text left in the body",
               "found: %s" % ", ".join(found) if found else "")

    noindex_hits = [n for n in NOINDEX if n in lowered]
    report.add(not noindex_hits, "no search-exclusion instruction in the body",
               "found: %s" % ", ".join(noindex_hits) if noindex_hits else "")

    buttons = re.findall(r"<a\b[^>]*class=\"[^\"]*button[^\"]*\"[^>]*>(.*?)</a>", html, re.S | re.I)
    if buttons:
        weak = [b.strip() for b in buttons if len(strip_tags(b).strip()) < 8]
        report.add(not weak, "call-to-action labels name the destination",
                   "too vague: %s" % ", ".join(weak) if weak else "")
        missing_aria = re.findall(
            r"<a\b(?![^>]*aria-label)[^>]*class=\"[^\"]*button[^\"]*\"", html, re.I)
        report.add(not missing_aria, "call-to-action buttons carry aria-label",
                   "%d button(s) without one" % len(missing_aria) if missing_aria else "")

    disclaimers = re.findall(r"<blockquote\b[^>]*disclaimer[^>]*>", html, re.I)
    if disclaimers:
        blocks = re.findall(r"<(?:p|h2|h3|blockquote|table|figure|div|ul|ol)\b", html, re.I)
        first_tag = re.search(r"<(\w+)[^>]*>", html.strip())
        top_ok = bool(first_tag and first_tag.group(1).lower() == "blockquote")
        report.add(top_ok, "top disclosure is the first block",
                   "" if top_ok else "found <%s> first" % (first_tag.group(1) if first_tag else "?"))
        tail = html.rstrip()[-400:].lower()
        report.add("disclaimer" in tail, "bottom disclosure is the last block")
        left = re.findall(r"\[[A-Z_]{3,}\]", html)
        report.add(not left, "disclosure placeholders were replaced",
                   "still present: %s" % ", ".join(sorted(set(left))) if left else "")

    if title:
        report.add(len(title) <= 70, "title is 70 characters or fewer",
                   "%d characters -- the tail gets truncated in results" % len(title))
        report.add(title.count(",") <= 1, "title uses at most one comma")
        report.add(not re.search(r"[|/]|\s-\s", title),
                   "title does not chain keywords with separators",
                   "use one comma, not | / or -")
        missing = [k.strip() for k in keywords.split(",")
                   if k.strip() and k.strip().lower() not in title.lower()]
        report.add(not missing, "every declared keyword appears in the title",
                   "missing: %s" % ", ".join(missing) if missing else "")

        promise = NUMBER_PROMISE.search(title)
        if promise:
            promised = int(promise.group(1))
            headings = len(re.findall(r"<h2\b", lowered))
            items = len(re.findall(r"<li\b", lowered))
            delivered = headings if headings >= promised else items
            report.add(delivered >= promised,
                       "the body delivers the count promised in the title",
                       "title promises %d, body has %d h2 and %d li"
                       % (promised, headings, items))

    words = len(text.split())
    report.add(words >= 400, "body has at least 400 words",
               "%d words -- too thin to rank or to be useful" % words)


def check_slug(slug, report):
    report.add(bool(SLUG.match(slug)), "slug is lowercase ascii with hyphens",
               "" if SLUG.match(slug) else "got %r" % slug)
    report.add(len(slug) <= 60, "slug is 60 characters or fewer", "%d characters" % len(slug))
    report.add(2 <= slug.count("-") + 1 <= 6, "slug is 2-6 words",
               "%d words" % (slug.count("-") + 1))
    report.add("%" not in slug, "slug is not percent-encoded",
               "the title was left as the URL")


def check_featured(path, slug, report):
    image = Path(path)
    if not image.is_file():
        report.add(False, "lead image file exists", "not found: %s" % image)
        return

    report.add(not FEATURED_RAW_NAME.match(image.name),
               "lead image is not the generator's default filename",
               "rename to <slug>-featured.png" if FEATURED_RAW_NAME.match(image.name) else "")
    report.add(bool(FEATURED_NAME.match(image.name)),
               "lead image filename matches <slug>-featured.png",
               "" if FEATURED_NAME.match(image.name) else "got %r" % image.name)
    if slug:
        expected = "%s-featured.png" % slug
        report.add(image.name == expected, "lead image filename matches the slug",
                   "" if image.name == expected else "expected %s" % expected)

    size = read_png_size(image)
    if size is None:
        report.add(False, "lead image is a readable PNG", "could not read the PNG header")
        return
    width, height = size
    ratio = width / height if height else 0
    off_by = abs(ratio - FEATURED_RATIO) / FEATURED_RATIO
    report.add(off_by <= FEATURED_RATIO_TOLERANCE, "lead image is 16:9",
               "%dx%d is %.3f:1 -- bands will show in card layouts" % (width, height, ratio))
    report.add(width >= FEATURED_MIN_WIDTH, "lead image is at least %dpx wide" % FEATURED_MIN_WIDTH,
               "%dpx" % width)


def check_handoff(path, report):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    lowered = text.lower()

    for needle, label in HANDOFF_REQUIRED:
        report.add(needle in lowered, "handoff keeps the %s" % label)

    report.add("<article_html>" in lowered and "</article_html>" in lowered,
               "handoff wraps the body in ARTICLE_HTML markers")

    hits = [n for n in NOINDEX if n in lowered]
    # "do not tick No Index" is an instruction against it, not an instruction for it.
    real = [n for n in hits if not re.search(
        r"(do not|don't|never|untick|leave)[^.\n]{0,60}" + re.escape(n), lowered)]
    report.add(not real, "handoff contains no index-blocking instruction",
               "found: %s" % ", ".join(real) if real else "")

    left = re.findall(r"\[[A-Z][A-Z _0-9]{2,}\]", text)
    report.add(not left, "handoff placeholders were filled in",
               "still present: %s" % ", ".join(sorted(set(left))) if left else "")


def main():
    ap = argparse.ArgumentParser(description="Mechanical checks on a blog post.")
    ap.add_argument("html", help="path to the body HTML, or - for stdin")
    ap.add_argument("--pattern", required=True, help="primary pattern name")
    ap.add_argument("--title", default="")
    ap.add_argument("--keywords", default="",
                    help="comma separated keywords that must appear in the title")
    ap.add_argument("--slug", default=None)
    ap.add_argument("--featured", default=None, help="path to the lead image PNG")
    ap.add_argument("--handoff", default=None, help="path to the handoff prompt file")
    args = ap.parse_args()

    if args.html == "-":
        html = sys.stdin.read()
    else:
        source = Path(args.html)
        if not source.is_file():
            print("[fail] html not found: %s" % source)
            return 1
        html = source.read_text(encoding="utf-8", errors="replace")

    report = Report()

    print("body")
    check_body(html, args.pattern, args.title, args.keywords, report)

    if args.slug is not None:
        print("\nslug")
        check_slug(args.slug, report)

    if args.featured is not None:
        print("\nlead image")
        check_featured(args.featured, args.slug, report)

    if args.handoff is not None:
        print("\nhandoff prompt")
        check_handoff(args.handoff, report)

    print()
    code = report.render()
    if code:
        print("Fix and rerun. Do not report `passed` for a run that failed.")
    else:
        print("Mechanical checks only. Now read it against references/writing-rules.md.")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
