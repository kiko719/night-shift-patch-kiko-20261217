#!/usr/bin/env python3
"""Night Shift 03:00 — retro-futuristic mission patch entry.

The card shows a headset operator silhouette against a crescent moon,
ringed by a coffee-steam orbit, lettered only "NIGHT SHIFT" and
"03:00". This script copies the bundled entry.png to the grader
output directory after validating it is a 1024x1024 PNG of at most
1 MiB. Standard library only; no image libraries are imported.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576


def read_png_dimensions(data):
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over {MAX_BYTES}", file=sys.stderr)
        return 1

    try:
        width, height = read_png_dimensions(data)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"entry.png is {width}x{height}, expected 1024x1024", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    copied = destination.read_bytes()
    if copied != data:
        print("copied entry.png does not match the bundled image", file=sys.stderr)
        return 1

    print(f"entry.png {width}x{height} {len(data)} bytes -> {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
