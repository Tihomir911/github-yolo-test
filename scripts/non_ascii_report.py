#!/usr/bin/env python3
"""Report non-ASCII characters in a UTF-8 text file."""
import argparse
from collections import Counter
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        content = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    chars = Counter(char for char in content if ord(char) > 127)
    if not chars:
        print("No non-ASCII characters found.")
        return 0
    for char, count in sorted(chars.items(), key=lambda item: (-item[1], ord(item[0]))):
        print(f"U+{ord(char):04X} {char!r}: {count}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
