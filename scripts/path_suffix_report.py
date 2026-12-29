#!/usr/bin/env python3
"""List file suffixes and their counts in a directory tree."""
import argparse
from collections import Counter
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path("."))
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error(f"not a directory: {args.directory}")
    counts = Counter(p.suffix.lower() or "[none]" for p in args.directory.rglob("*") if p.is_file())
    for suffix, count in sorted(counts.items()):
        print(f"{suffix}: {count}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
