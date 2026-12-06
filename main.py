#!/usr/bin/env python3
"""Write entry.png to the output directory (news-image-20261206).

The image sums up the world news of Sunday, 6 December 2026. This
program only copies the image that ships in this repository next to it;
it reads no network, no environment secret and no file outside the repo.
"""

import os
import shutil
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.png"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(ENTRY, dest)
    if dest.stat().st_size != ENTRY.stat().st_size:
        print("error: copied entry.png has an unexpected size", file=sys.stderr)
        return 1
    print("wrote", dest, dest.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
