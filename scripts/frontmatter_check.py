#!/usr/bin/env python3
"""Check whether a Markdown file has a closed YAML-style front matter block."""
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
    if not lines or lines[0].strip() != "---":
        print("No front matter block at file start.")
        return 0
    for number, line in enumerate(lines[1:], 2):
        if line.strip() in {"---", "..."}:
            print(f"Front matter closed at line {number}.")
            return 0
    print("Front matter starts but has no closing delimiter.")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
