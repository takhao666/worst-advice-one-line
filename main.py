#!/usr/bin/env python3
"""One line (<=140 chars): the worst advice ever actually followed.
Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output) and prints it."""
import os

LINE = ("'Never pay a plumber for what YouTube can teach you,' said Dad. "
        "I saved $200, flooded the kitchen, and the goldfish now own a duplex.")

def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
