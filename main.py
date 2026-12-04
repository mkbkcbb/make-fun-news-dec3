"""make.fun entry: Sum up 3 December 2026 world news in one image.

Deterministic, no network: copies the bundled image to /output/entry.png.
Runs twice, writes the same bytes both times.
"""
import hashlib
import os
import shutil
import sys


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 {digest})")


if __name__ == "__main__":
    sys.exit(main())
