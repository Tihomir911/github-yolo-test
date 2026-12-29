#!/usr/bin/env python3
"""Compute or verify a file's SHA-256 digest."""

import argparse
import hashlib
import hmac
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--check", metavar="SHA256", help="compare against an expected digest")
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error(f"not a regular file: {args.file}")

    actual = sha256_file(args.file)
    print(actual)
    if args.check:
        matches = hmac.compare_digest(actual.lower(), args.check.strip().lower())
        print("OK: digest matches" if matches else "ERROR: digest mismatch")
        return 0 if matches else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
