"""Entry: a tiny flour-dusted kitchen robot proudly holding a lopsided sourdough.

Copies the bundled artwork.png to /output/entry.png when that directory is
writable (the grader), and falls back to ./entry.png for local runs.
Standard library only.
"""

import os
import shutil
import sys


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "artwork.png")


def pick_destination():
    output_dir = "/output"
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        return os.path.join(output_dir, "entry.png")
    return os.path.join(os.getcwd(), "entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def check_artwork(path):
    """Refuse to ship anything the gate would reject outright."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"artwork is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError("artwork is not a PNG")


def main():
    src = source_path()
    if not os.path.isfile(src):
        print(f"missing artwork: {src}", file=sys.stderr)
        return 1
    try:
        check_artwork(src)
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1
    dest = pick_destination()
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
