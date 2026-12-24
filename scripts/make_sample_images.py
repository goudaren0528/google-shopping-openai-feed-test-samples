#!/usr/bin/env python3
"""Generate the synthetic dimension samples in ../images/.

Each file is a plain solid-colour PNG with no product imagery and no merchant
data. They exist so a reader can verify that an image size check must decode the
real file header: the pass sample is 500 x 500 and the fail sample is 499 x 500,
one pixel under the 2027-01-31 minimum. The filename is only a label; decode the
file before trusting it.

Usage: python3 scripts/make_sample_images.py
"""
import struct
import zlib
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "images"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def chunk(kind: bytes, data: bytes) -> bytes:
    return (
        struct.pack(">I", len(data))
        + kind
        + data
        + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    )


def png(width: int, height: int, rgb: tuple[int, int, int]) -> bytes:
    raw = b"".join(b"\x00" + bytes(rgb) * width for _ in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return PNG_SIGNATURE + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    samples = {
        "google-shopping-500x500-pass.png": (500, 500, (16, 122, 72)),
        "google-shopping-499x500-fail.png": (499, 500, (178, 60, 60)),
    }
    for name, (width, height, rgb) in samples.items():
        target = OUT / name
        target.write_bytes(png(width, height, rgb))
        print(f"{name}: {width}x{height}, {target.stat().st_size} bytes")


if __name__ == "__main__":
    main()
