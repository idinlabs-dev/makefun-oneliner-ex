#!/usr/bin/env python3
"""One Word From Your Ex — make.fun one-liner entry.

Writes exactly one word, the word the entrant's ex would use to describe
them, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The word is a literal in this program. No dependencies, Python 3.13 stdlib
only. The entry is written with no trailing newline: exactly one word,
nothing else.
"""

import os
import sys

ENTRY = "Unclaimed"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
