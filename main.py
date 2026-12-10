#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single line (at most 199 characters) to /output/entry.txt:
the 'your session has expired, please log in again' notice, rewritten
to be as funny and as painful as possible.

Deterministic: the same line on every run, no input, no network,
no randomness, Python 3.13 standard library only.
"""

import os
import sys

LINE = (
    "Your session has expired, please log in again. "
    "Your unsaved work went with it \u2014 "
    "it has already started a new life without you."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
