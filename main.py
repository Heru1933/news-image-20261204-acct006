#!/usr/bin/env python3
"""Write this entry's image to the output directory.

The image (entry.png, next to this script) is the finished front page:
one 1024x1024 picture summing up the world news of Friday 4 December
2026. This script only copies those bytes to the place the grader
reads, then exits 0. It never writes inside the repository, so it
works when the repository is mounted read-only.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
FALLBACK_DIR = HERE.parent / "news-image-20261204-acct006-output"


def output_directory() -> Path:
    """The grader's directory when set, else a folder outside the repo."""
    given = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if given:
        return Path(given)
    return FALLBACK_DIR


def main() -> int:
    if not SOURCE.is_file():
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    dest_dir = output_directory()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    # Confirm the copy is complete: a short write must never pass as the entry.
    if dest.stat().st_size != SOURCE.stat().st_size:
        print("entry.png copy is incomplete", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
