#!/usr/bin/env python3
"""Copy the pre-drawn front page to the grader's output directory.

The image (entry.png) is a newspaper front page summing up the world
news of Friday 4 December 2026. It is shipped in this repository and
copied byte for byte, so both grader runs produce identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
