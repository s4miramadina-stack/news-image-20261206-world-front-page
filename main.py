"""make.fun news-image-20261206 entry: Sunday 6 December 2026's world news in one image.

The image (entry.png beside this file) is drawn offline by render.py from stories.json,
which holds only stories that happened, or were first reported, on 6 December 2026.
This program needs no network: it copies those exact bytes to /output/entry.png, so
every run writes the same file.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
LIMIT = 1048576  # 1 MiB gate


def main() -> int:
    size = os.path.getsize(SRC)
    if size > LIMIT:
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))
    print(f"wrote {os.path.join(OUT_DIR, 'entry.png')} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
