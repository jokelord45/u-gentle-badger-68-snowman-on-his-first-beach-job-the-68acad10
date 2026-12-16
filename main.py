"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Writes the entry picture (1024x1024 PNG, under 1 MiB) to /output/entry.png.

The picture: a proud snowman working his first day as a beach ice cream
seller under a pink parasol that is slightly too small to shade him. He
wears a tilted paper soda-jerk hat, a red bow tie and an apron, holds up a
double-scoop cone in one twig hand and gives a confident thumbs-up with
the other -- bravely pretending he is not melting, even as drips run down
his face, one eye slides, the scoops on his striped cart slump, and a
puddle spreads around his base in the sand. A crab in sunglasses and a
seagull fanning him with a palm leaf complete the sight gag.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
