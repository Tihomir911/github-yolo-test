#!/usr/bin/env python3
"""Search UTF-8 text files recursively for a literal phrase."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("phrase")
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error(f"not a directory: {args.directory}")
    if not args.phrase:
        parser.error("phrase must not be empty")
    for path in sorted(args.directory.rglob("*")):
        if not path.is_file():
            continue
        try:
            with path.open(encoding="utf-8") as stream:
                for number, line in enumerate(stream, 1):
                    if args.phrase in line:
                        print(f"{path}:{number}:{line.rstrip()}")
        except (OSError, UnicodeError):
            continue
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
