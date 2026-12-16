# SPDX-License-Identifier: MIT
"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Writes the entry picture to /output/entry.png.

The picture: a proud snowman working his first day as a beach ice cream
seller under a pink parasol that is slightly too small to shade him. He
wears a tilted paper soda-jerk hat, a red bow tie and an apron, holds up a
double-scoop cone in one twig hand and gives a confident thumbs-up with
the other -- bravely pretending he is not melting, even as drips run down
his face, one eye slides, the scoops on his striped cart slump, and a
puddle spreads around his base in the sand. A crab in sunglasses and a
seagull fanning him with a palm leaf complete the sight gag.

Gate (from the bounty rules): a whole PNG, 1024x1024 pixels, at most
1 MiB. This program checks all three itself before writing anything, so a
swapped or truncated picture.png fails loudly here instead of silently
scoring Valid=0 in front of the judge.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB gate
EXPECTED_SIZE = (1024, 1024)


def png_dimensions(path):
    """Return (width, height) from the PNG IHDR chunk, or None if not PNG.

    IHDR is always the first chunk: 8-byte signature, then length (4),
    type b"IHDR" (4), then width and height as big-endian uint32s.
    """
    with open(path, "rb") as f:
        header = f.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        return None
    if header[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def check_gate(path):
    """Raise ValueError unless path passes the picture gate."""
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError("picture.png is empty")
    if size > MAX_BYTES:
        raise ValueError(f"picture.png is {size} bytes, gate is at most {MAX_BYTES}")
    dims = png_dimensions(path)
    if dims is None:
        raise ValueError("picture.png is not a PNG (bad signature/IHDR)")
    if dims != EXPECTED_SIZE:
        raise ValueError(f"picture.png is {dims[0]}x{dims[1]}, gate is 1024x1024")
    # A whole PNG ends with the 12-byte IEND chunk; a truncated file that
    # still has a valid header would pass the checks above but fail the
    # scorer's "whole PNG" gate, so verify the tail too.
    with open(path, "rb") as f:
        f.seek(-12, os.SEEK_END)
        tail = f.read(12)
    if tail[4:8] != b"IEND":
        raise ValueError("picture.png has no IEND chunk (truncated?)")
    return size


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    try:
        size = check_gate(SOURCE)
    except (OSError, ValueError) as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Copy to a temp name in the same directory, then rename: the judge
    # only ever sees either no entry.png or the complete picture, never a
    # half-copied one if the run is interrupted mid-copy.
    tmp = OUTPUT + ".tmp"
    shutil.copyfile(SOURCE, tmp)
    if os.path.getsize(tmp) != size:
        os.unlink(tmp)
        print("copy size mismatch, entry not written", file=sys.stderr)
        return 1
    os.replace(tmp, OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
