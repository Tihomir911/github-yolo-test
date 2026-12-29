#!/usr/bin/env python3
"""List Markdown reference-style link definitions."""
import argparse
import re
from pathlib import Path

DEFINITION = re.compile(r'^\s*\[([^\]]+)\]:\s*(\S+)')

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    for number, line in enumerate(lines, 1):
        match = DEFINITION.match(line)
        if match:
            print(f"{number}: [{match.group(1)}] -> {match.group(2)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
