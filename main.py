"""News-image entry for make.fun's "Sum up 27 November's world news in one image".

Copies the pre-rendered 1024x1024 broadsheet PNG held in this repository
(entry.png) to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Stdlib only (os, shutil): no Pillow, no network, deterministic. The
grader runs in a plain python:3.13 image, so the program must not import
anything beyond the standard library. entry.png is the verified render
of the same broadsheet; copying it byte-for-byte keeps the output
identical to the render the entry was built from.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(outdir, exist_ok=True)
        path = os.path.join(outdir, "entry.png")
        shutil.copyfile(src, path)
    except OSError:
        path = "entry.png"
        shutil.copyfile(src, path)
    print("wrote", path)


if __name__ == "__main__":
    main()
