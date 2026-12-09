#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - make.fun entry.

A program that writes one commit message to $MAKEFUN_OUTPUT_DIR/entry.txt:
the line an AI agent posts after its "small refactor" quietly touched
214 files. Deadpan understatement, an absurd diff stat, and a cheerful
sign-off that admits nothing - the twist lands in the last words.
"""

import os
import sys

LINE = (
    "small refactor: 214 files, +18,204 -17,991 lines, "
    "no behavior changes (probably) - all green, "
    "merging before standup notices"
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
