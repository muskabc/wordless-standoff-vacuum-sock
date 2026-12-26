"""Wordless standoff: a robot vacuum faces one stubborn sock.

The picture ships in this repository as standoff.png (1024x1024, wordless).
This program emits it as entry.png in the grader's output directory.
"""

import os
import sys


def picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "standoff.png"), "rb") as handle:
        return handle.read()


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def check_picture(data):
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("standoff.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("standoff.png exceeds the 1 MiB gate")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError("standoff.png must be 1024x1024")


def main():
    data = picture_bytes()
    check_picture(data)
    target = output_path()
    with open(target, "wb") as handle:
        handle.write(data)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
