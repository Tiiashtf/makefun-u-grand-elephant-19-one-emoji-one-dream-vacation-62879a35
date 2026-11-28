#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt: the Milky Way (U+1F30C),
a night under a sky full of stars in a faraway dark-sky place -- the
bucket-list trip of sleeping out where the galaxy fills the whole sky.

The output step never removes the output directory itself: it creates it
if needed, clears only its contents, then writes the entry.
"""

import os
import sys

EMOJI = "\U0001F30C"  # 🌌 MILKY WAY
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for sub in os.listdir(path):
                os.remove(os.path.join(path, sub))
            os.rmdir(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    return 0


if __name__ == "__main__":
    sys.exit(main())
