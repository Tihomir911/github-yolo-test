#!/usr/bin/env python3
"""Count fenced code blocks in a Markdown file."""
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
    count = 0
    opened = False
    marker = ""
    for line in lines:
        value = line.lstrip()
        if not opened and (value.startswith("```") or value.startswith("~~~")):
            marker = value[:3]
            opened = True
            count += 1
        elif opened and value.startswith(marker) and value.strip(marker + " \t") == "":
            opened = False
    print(f"Fenced code blocks: {count}")
    if opened:
        print("Warning: final code fence is not closed.")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
