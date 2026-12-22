#!/usr/bin/env python3
"""The cat clearly did not knock over that mug. The goldfish did.

One square picture: a grey house cat sits calmly beside a freshly
knocked-over teal coffee mug, wearing huge innocent side-glancing eyes
and accusingly pointing one paw at a shocked goldfish in its bowl --
while its other front paw stands wet and dripping with coffee in the
spill. The gag reads at a glance with no caption: calm cat, tipped
mug, spilled coffee, and an alibi nobody believes.

The artwork was generated for this entry and is committed beside this
script as entry.png (1024x1024, under the 1 MiB gate). This program
writes it to /output/entry.png, verifying the PNG signature and the
1024x1024 dimensions from the IHDR chunk before copying, so a damaged
asset fails loudly instead of shipping an invalid picture.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEFAULT_OUT = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED = (1024, 1024)
MAX_BYTES = 1_048_576


def png_dimensions(path):
    """Return (width, height) read from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk first")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    out = os.environ.get("ENTRY_OUT", DEFAULT_OUT)
    width, height = png_dimensions(SOURCE)
    if (width, height) != EXPECTED:
        raise ValueError(f"entry.png is {width}x{height}, need 1024x1024")
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SOURCE, out)
    print(f"wrote {out}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
