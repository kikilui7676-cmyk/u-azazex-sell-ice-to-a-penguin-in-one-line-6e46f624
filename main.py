#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes the single-line sales pitch for the make.fun bounty
"Sell Ice to a Penguin in One Line" to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is at most 199 characters and stands on its own as the pitch.
"""

import os

LINE = "She said yes to a pebble; imagine what she says to a diamond that melts \u2014 one cube, hand-cut from your glacier, delivered to your flipper, while the whole colony watches you propose like an emperor."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
