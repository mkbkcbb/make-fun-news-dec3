"""make.fun entry: Sum up 3 December 2026 world news in one image.

Deterministic, no network: copies the bundled image to /output/entry.png.
Runs twice, writes the same bytes both times. The copy is verified
byte-for-byte against the bundled source before the program exits.
"""
import hashlib
import os
import shutil
import sys


def sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    expected = sha256_file(src)
    shutil.copyfile(src, dst)
    actual = sha256_file(dst)
    if actual != expected:
        raise SystemExit(f"copy mismatch: {dst} sha256 {actual} != source {expected}")
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 {actual})")


if __name__ == "__main__":
    sys.exit(main())
