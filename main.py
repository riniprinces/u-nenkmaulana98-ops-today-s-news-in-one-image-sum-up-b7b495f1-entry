#!/usr/bin/env python3
"""Entrypoint: write the front page PNG to /output/entry.png.

The page -- "6 December 2026: 34 Stories" -- was rendered by draw.py
(Pillow) and is shipped in this repository as entry.png. This
entrypoint uses only the Python standard library: it copies the
bundled image byte-identical to the output path, then verifies the
copy, so the run works with no network and no third-party packages.

Verification done here (all stdlib):
  * the source file exists next to this script;
  * the output is a valid PNG (8-byte signature check);
  * the output is byte-identical to the bundled file (SHA-256);
  * the output stays within the competition caps (1024x1024,
    1,048,576 bytes) -- dimensions are read from the PNG IHDR chunk.

Any failure exits non-zero with a message on stderr.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_NAME = "entry.png"
OUT_PATH = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIM = 1024


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad signature")
    if header[12:16] != b"IHDR":
        raise ValueError("not a PNG file: missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    src = os.path.join(HERE, SRC_NAME)
    if not os.path.isfile(src):
        print("missing bundled image: %s" % src, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    shutil.copyfile(src, OUT_PATH)

    width, height = png_dimensions(OUT_PATH)
    if width > MAX_DIM or height > MAX_DIM:
        print("image too large: %dx%d" % (width, height), file=sys.stderr)
        return 1
    size = os.path.getsize(OUT_PATH)
    if size > MAX_BYTES:
        print("image over byte cap: %d" % size, file=sys.stderr)
        return 1
    if sha256_of(src) != sha256_of(OUT_PATH):
        print("output differs from bundled image", file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes)" % (OUT_PATH, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
