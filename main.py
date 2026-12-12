#!/usr/bin/env python3
"""One-line BTC/USD call for tomorrow, written to a text file.

Read taken 12 Dec 2026 with spot near $47,464 and the day's low at
$45,649: US spot ETFs printed a final $197.2M outflow on Friday
11 Dec, FBTC -$121.4M and IBIT -$75.8M, the second outflow day in a
row. Tomorrow is Sunday, so no ETF bid returns until Monday and the
transmission runs through weekend stops under the $45,649 low.
Call: $45,214.60, about 4.7% under spot and $434 through the low.
"""

import os
import sys

ENTRY = (
    "BTC/USD closes at $45,214.60 tomorrow as Sunday stops under "
    "the $45,649 low extend FBTC's $121M and IBIT's $76M Friday "
    "ETF exits, with no ETF bid until Monday."
)


OPENING = "BTC/USD closes at $45,214.60 tomorrow as "
ANCHORS = ("Sunday stops", "$45,649 low", "FBTC's $121M",
           "IBIT's $76M", "Friday ETF exits", "no ETF bid until Monday")


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry is %d chars; gate is 1-160" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry has to fit on a single line")
    if not text.startswith(OPENING):
        raise ValueError("entry must open with the exact close call")
    for anchor in ANCHORS:
        if anchor not in text:
            raise ValueError("entry lost its %s anchor" % anchor)
    if ". " in text or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print("entry ready: %d chars at %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
