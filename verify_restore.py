"""Verify a restored file offline against a trusted SHA-256 checksum."""

import argparse
import hashlib
from pathlib import Path
import re
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    parser.add_argument("sha256", help="64 hexadecimal digits recorded before restore")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-fA-F]{64}", args.sha256):
        parser.error("expected a 64-digit hexadecimal SHA-256 checksum")

    digest = hashlib.sha256()
    try:
        with args.artifact.open("rb") as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError as error:
        parser.error(str(error))

    if digest.hexdigest() != args.sha256.lower():
        print("SHA-256 mismatch", file=sys.stderr)
        return 1
    print("SHA-256 verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
