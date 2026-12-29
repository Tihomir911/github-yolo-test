#!/usr/bin/env python3
"""Indent every non-empty line in a UTF-8 text file."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--spaces", type=int, default=4)
    args = parser.parse_args()
    if not 0 <= args.spaces <= 32:
        parser.error("--spaces must be between 0 and 32")
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    prefix = " " * args.spaces
    for line in lines:
        print(prefix + line if line else "")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
