#!/usr/bin/env python3
"""Copy the entry image to /output/entry.png, validating it first.

The image is the repository asset entry.png: a 1024x1024 PNG summing up
the world news of Friday 27 November 2026. Only the standard library is
used; the program reads no network and writes the same bytes every run.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != PNG_MAGIC:
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    width, height = read_png_size(SOURCE)
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png must be 1024x1024, got {width}x{height}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    out_width, out_height = read_png_size(OUTPUT)
    if (out_width, out_height) != (1024, 1024):
        raise ValueError("written entry.png failed validation")
    src_size = os.path.getsize(SOURCE)
    out_size = os.path.getsize(OUTPUT)
    if out_size != src_size:
        raise ValueError(
            f"written entry.png is {out_size} bytes, expected {src_size}"
        )
    print(f"wrote {OUTPUT} ({out_width}x{out_height}, {out_size} bytes)")


if __name__ == "__main__":
    main()
