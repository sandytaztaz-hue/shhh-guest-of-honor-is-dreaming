#!/usr/bin/env python3
"""Shhh — the guest of honor is dreaming.

One image: a grandpa fast asleep in his favorite armchair, a party hat
crooked on his head and his orange cat asleep on his lap in a tiny
matching hat, while five relatives freeze around him mid-surprise —
lit cake, balloons, confetti popper, party blower — every one of them
shushing the others so nobody wakes him.

This program writes that single image to /output/entry.png.
"""

import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DESTINATION = Path("/output/entry.png")
MAX_BYTES = 1_048_576  # the gate's 1 MiB ceiling
MAX_SIDE = 1024  # the gate's pixel ceiling, each side


def check_png(path: Path) -> tuple[int, int]:
    """Return (width, height), refusing anything the gate would refuse."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024 gate")
    return width, height


def main() -> None:
    width, height = check_png(SOURCE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    size = DESTINATION.stat().st_size
    print(f"wrote {DESTINATION} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
