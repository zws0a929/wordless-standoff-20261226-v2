#!/usr/bin/env python3
"""High Noon on the Rug.

Writes one wordless visual-comedy image: a round robot vacuum in a tiny
cowboy hat locked in a western high-noon standoff with one stubborn
striped sock wearing a bandana and sheriff star, on a living-room rug.
No text anywhere in the image. Standard library only.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_DIMENSION = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "scene.png")


def copy_scene(destination):
    """Copy the bundled scene image to the destination path."""
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("bundled scene.png is missing")
    shutil.copyfile(SOURCE, destination)
    return destination


def check_png(path):
    """Verify PNG signature, dimensions, and the 1 MiB size gate."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB: %d bytes" % size)
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("entry.png too large: %dx%d" % (width, height))
    return width, height, size


def prepare_output_dir():
    """Resolve, create, and return the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return output_dir


def main():
    output_dir = prepare_output_dir()
    destination = os.path.join(output_dir, "entry.png")
    copy_scene(destination)
    os.chmod(destination, 0o644)
    width, height, size = check_png(destination)
    print("%s %dx%d %d bytes" % (destination, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
