#!/usr/bin/env python3
"""Report lines containing tab characters."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    found = 0
    for number, line in enumerate(lines, 1):
        count = line.count("\t")
        if count:
            print(f"{number}: {count} tab(s)")
            found += count
    print(f"Total tabs: {found}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
