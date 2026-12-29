#!/usr/bin/env python3
"""Report repeated non-empty lines in a text file."""
import argparse
from collections import Counter
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        lines = [line for line in args.file.read_text(encoding="utf-8").splitlines() if line.strip()]
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    duplicates = [(line, count) for line, count in Counter(lines).items() if count > 1]
    for line, count in sorted(duplicates, key=lambda item: (-item[1], item[0])):
        print(f"{count:>4} {line}")
    print(f"Repeated values: {len(duplicates)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
