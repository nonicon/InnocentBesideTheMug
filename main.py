#!/usr/bin/env python3
"""Innocent Beside the Mug - entry program.

Copies the completed square image bundled in this repository to the
output directory as entry.png. Before writing anything, it verifies
with the standard library alone that the picture is a whole 1024x1024
PNG within the 1 MiB size gate, so a damaged asset fails loudly here
instead of reaching the judge.
"""

import os
import struct
import sys

MAX_BYTES = 1024 * 1024
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def verify_png(data: bytes) -> None:
    """Raise ValueError unless data is a 1024x1024 PNG inside the gate."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # The IHDR chunk follows the signature: length (4), type (4), then
    # width and height as big-endian unsigned integers.
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    if b"IEND" not in data[-16:]:
        raise ValueError("entry.png is truncated: no IEND chunk at the end")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    verify_png(data)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(data)
    print(f"wrote {destination} ({len(data)} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
