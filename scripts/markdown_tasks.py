#!/usr/bin/env python3
"""Summarize checked and unchecked Markdown task list items."""
import argparse
import re
from pathlib import Path

TASK = re.compile(r"^\s*[-*+]\s+\[([ xX])\]\s+")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    checked = unchecked = 0
    for line in lines:
        match = TASK.match(line)
        if match:
            if match.group(1).lower() == "x":
                checked += 1
            else:
                unchecked += 1
    print(f"Completed: {checked}")
    print(f"Open:      {unchecked}")
    print(f"Total:     {checked + unchecked}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
