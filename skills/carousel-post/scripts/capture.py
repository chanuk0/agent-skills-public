#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Card HTML -> PNG, using headless Chrome or Edge. Nothing to install.

    python capture.py <cards folder>
    python capture.py <cards folder> --size 1080x1080
    python capture.py <cards folder>/card-03.html

Point --chrome at a browser binary, or set CAROUSEL_BROWSER, if it isn't found.
"""

from __future__ import annotations

import argparse
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - older interpreters
        pass

CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]


def find_browser(explicit=None):
    if explicit:
        path = Path(explicit)
        if path.exists():
            return str(path)
        sys.exit("[fail] browser not found at: %s" % explicit)

    from_env = os.environ.get("CAROUSEL_BROWSER")
    if from_env and Path(from_env).exists():
        return from_env

    for candidate in CANDIDATES:
        if Path(candidate).exists():
            return candidate

    for name in ("chrome", "google-chrome", "chromium", "chromium-browser", "msedge"):
        found = shutil.which(name)
        if found:
            return found

    sys.exit(
        "[fail] could not find Chrome or Edge.\n"
        "  pass the path:      --chrome <path to the browser binary>\n"
        "  or set the env var: CAROUSEL_BROWSER"
    )


def png_size(path):
    """Width and height from the PNG IHDR chunk. No third-party library needed."""
    try:
        with open(path, "rb") as handle:
            header = handle.read(24)
    except OSError:
        return None
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", header[16:24])


def shoot(browser, html, png, width, height, budget):
    """Capture one card. Returns a failure reason, or an empty string on success."""
    png.parent.mkdir(parents=True, exist_ok=True)
    # Chrome resolves a relative --screenshot path against its own working directory,
    # so always hand it an absolute one.
    png = png.resolve()
    if png.exists():
        png.unlink()

    with tempfile.TemporaryDirectory(prefix="carousel-cap-") as profile:
        command = [
            browser,
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-extensions",
            "--force-device-scale-factor=1",
            "--window-size=%d,%d" % (width, height),
            "--virtual-time-budget=%d" % budget,
            "--user-data-dir=%s" % profile,
            "--screenshot=%s" % png,
            Path(html).resolve().as_uri(),
        ]
        try:
            result = subprocess.run(command, capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            return "timed out after 120s"

    if not png.exists():
        tail = (result.stderr or result.stdout or "").strip().splitlines()[-3:]
        return "no PNG produced " + (" / ".join(tail) if tail else "")

    size = png_size(png)
    if size and size != (width, height):
        return "wrong size %dx%d (expected %dx%d)" % (size[0], size[1], width, height)
    return ""


def main():
    ap = argparse.ArgumentParser(description="Capture card HTML to PNG.")
    ap.add_argument("target", help="a cards folder, or a single .html file")
    ap.add_argument("--size", default="1080x1350", help="default 1080x1350 (4:5)")
    ap.add_argument("--out", default=None, help="PNG output folder (default: next to the HTML)")
    ap.add_argument("--only", default=None, help="only files whose name contains this")
    ap.add_argument("--budget", type=int, default=3000,
                    help="ms to wait for fonts and images (raise it if text renders wrong)")
    ap.add_argument("--chrome", default=None, help="path to the browser binary")
    args = ap.parse_args()

    try:
        width, height = (int(part) for part in args.size.lower().split("x"))
    except ValueError:
        sys.exit("[fail] bad --size: %s (expected e.g. 1080x1350)" % args.size)

    target = Path(args.target)
    if not target.exists():
        sys.exit("[fail] path does not exist: %s" % target)

    if target.is_file():
        pages = [target]
    else:
        pages = sorted(p for p in target.glob("*.html") if not p.name.startswith("_"))
    if args.only:
        pages = [p for p in pages if args.only in p.name]

    if not pages:
        sys.exit("[fail] no .html to capture in: %s" % target)

    browser = find_browser(args.chrome)
    outdir = Path(args.out) if args.out else None
    print("browser: %s" % browser)
    print("size: %dx%d - %d card(s)\n" % (width, height, len(pages)))

    failures = []
    for index, page in enumerate(pages, 1):
        png = (outdir or page.parent) / (page.stem + ".png")
        error = shoot(browser, page, png, width, height, args.budget)
        if error:
            failures.append((page.name, error))
            print("  [%d/%d] %s  FAIL %s" % (index, len(pages), page.name, error))
        else:
            kb = round(png.resolve().stat().st_size / 1024, 1)
            print("  [%d/%d] %s  -> %s (%s KB)"
                  % (index, len(pages), page.name, png.name, kb))

    print()
    if failures:
        print("%d failed:" % len(failures))
        for name, error in failures:
            print("  - %s: %s" % (name, error))
        print("\nCheck that image paths are relative to the HTML and that base.css sits"
              " in the same folder.")
        return 1

    print("done -- %d card(s) captured (%s)"
          % (len(pages), outdir or pages[0].parent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
