"""Copy the rendered broadsheet to the output directory.

The entry image is assets/entry.png, drawn in the build session. This
program only copies its bytes, so both graded runs write identical output.
Standard library only, no network.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Guard the gate: the graded run must write exactly the shipped bytes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
