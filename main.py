"""Loaf Achieved: a flour-dusted robot's first sourdough.

Writes the shipped picture to /output/entry.png. Standard library only:
the grading sandbox installs nothing, so this copies bytes, nothing more.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"
MAX_BYTES = 1_048_576  # 1 MiB gate cap
MAX_SIDE = 1024  # gate cap, pixels per side


def check_png(path: str) -> tuple[int, int]:
    """Return (width, height) from the PNG IHDR, failing loudly if the
    shipped picture would break the gate's size caps."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"{width}x{height} exceeds {MAX_SIDE}px cap")
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError(f"{path} exceeds {MAX_BYTES} byte cap")
    return width, height


def main() -> int:
    width, height = check_png(SOURCE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({width}x{height}, {os.path.getsize(TARGET)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
