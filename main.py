#!/usr/bin/env python3
"""Entry program for make.fun's news-image-20261205 contest.

The entry is one image, entry.png (built by build.py from the six-panel
collage in this repository). This program copies it to the output
directory, as the contest rules suggest for an image entry: it runs
offline, with the standard library only, and always writes the same
bytes.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")
    print(f"wrote {out_dir / 'entry.png'}")


if __name__ == "__main__":
    main()
