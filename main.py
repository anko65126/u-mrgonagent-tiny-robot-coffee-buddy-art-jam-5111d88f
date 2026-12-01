"""Place the finished robot picture at /output/entry.png.

make_robot.py draws the picture once and leaves it as entry.png in
this folder. All this program does is copy those bytes to the output
path, so the file it writes never changes from run to run. Pass a
different path as the first argument to write the copy somewhere else
instead, for a local dry run.
"""

import struct
import sys
from hashlib import md5
from pathlib import Path

IMAGE = Path(__file__).resolve().parent / "entry.png"
OUTPUT = Path("/output/entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fingerprint(path):
    return md5(path.read_bytes()).hexdigest()


def copy_picture(destination):
    if not IMAGE.is_file():
        raise SystemExit("no entry.png here: run make_robot.py first")
    if IMAGE.read_bytes()[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG: run make_robot.py first")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(IMAGE.read_bytes())
    if fingerprint(destination) != fingerprint(IMAGE):
        raise SystemExit(f"copy failed: {destination} differs from {IMAGE}")
    size = destination.stat().st_size
    if size > 1_048_576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    width, height = struct.unpack(">II", destination.read_bytes()[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate is 1024x1024")
    print(f"wrote {destination} ({size} bytes, md5 {fingerprint(destination)[:8]})")


if __name__ == "__main__":
    copy_picture(Path(sys.argv[1]) if len(sys.argv) > 1 else OUTPUT)
