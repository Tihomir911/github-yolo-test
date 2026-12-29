#!/usr/bin/env python3
"""Print a UTF-8 text file with its line order reversed."""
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
    for line in reversed(lines):
        print(line)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
