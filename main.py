#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes a single one-liner (1-140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt, or ./output/entry.txt for local testing).
Stdlib only.
"""

import os
import sys

LINE = "The only failing test is the one I renamed 'flaky' on Friday, so technically we're green \u2014 ship it."


def main() -> int:
    # Defensive gate check: the entry must be 1-140 characters of text.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        print("entry line fails the 1-140 char gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
