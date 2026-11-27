#!/usr/bin/env python3
"""Entrypoint for news-image-20261126 (v2).

Copies the pre-rendered entry.png (built by build_image.py in this
same repository) into the output directory the harness requests.

Standard library only. No network, no randomness, no timestamps:
the output is byte-for-byte the image committed in this repository.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote " + dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
