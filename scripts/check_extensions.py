#!/usr/bin/env python3
"""Check whether files in a directory use allowed extensions."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("extensions", nargs="+", help="allowed extensions, such as .py .md")
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error(f"not a directory: {args.directory}")
    allowed = {e.lower() if e.startswith(".") else "." + e.lower() for e in args.extensions}
    invalid = sorted(p for p in args.directory.rglob("*") if p.is_file() and p.suffix.lower() not in allowed)
    for path in invalid:
        print(path)
    print(f"Files with unlisted extensions: {len(invalid)}")
    return 1 if invalid else 0

if __name__ == "__main__":
    raise SystemExit(main())
