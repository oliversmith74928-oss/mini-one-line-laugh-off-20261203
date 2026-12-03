#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line of text (1-200 chars, UTF-8) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Standard library only.
Never writes into the repository directory at grade time.
"""

import os
import sys

LINE = "My Roomba filed for divorce, claiming I never let it finish anything."


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        raise ValueError("entry line must be 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
