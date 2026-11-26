"""Entrypoint: copy entry.txt to the output directory.

Reads the one-line text from entry.txt (next to this file, or from
MAKEFUN_INPUT_DIR) and writes it verbatim to entry.txt inside
MAKEFUN_OUTPUT_DIR (default ./output). Only creates directories;
never deletes anything. The output is byte-identical to the input.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", here)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.join(here, "output"))

    src = os.path.join(input_dir, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()

    os.makedirs(output_dir, exist_ok=True)
    dst = os.path.join(output_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
