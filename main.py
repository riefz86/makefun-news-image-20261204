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
    # Guard the gate: refuse to hand the grader a file that is not a
    # whole PNG inside the competition's limits (1024x1024, 1 MiB).
    with open(dst, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        raise SystemExit("entry.png exceeds 1024x1024")
    if os.path.getsize(dst) > 1048576:
        raise SystemExit("entry.png exceeds 1 MiB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
