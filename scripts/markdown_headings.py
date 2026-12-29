#!/usr/bin/env python3
"""List Markdown headings and flag skipped heading levels."""
import argparse
import re
from pathlib import Path

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    previous = 0
    issues = 0
    for number, line in enumerate(lines, 1):
        match = HEADING.match(line)
        if not match:
            continue
        level = len(match.group(1))
        print(f"{number:4}: {'#' * level} {match.group(2)}")
        if previous and level > previous + 1:
            print(f"      warning: heading level jumps from {previous} to {level}")
            issues += 1
        previous = level
    return 1 if issues else 0

if __name__ == "__main__":
    raise SystemExit(main())
