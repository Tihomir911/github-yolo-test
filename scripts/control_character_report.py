#!/usr/bin/env python3
"""Report unusual control characters in a UTF-8 text file."""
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
    counts = Counter(ord(c) for c in content if ord(c) < 32 and c not in "\n\r\t\f")
    for code, count in sorted(counts.items()):
        print(f"U+{code:04X}: {count}")
    print(f"Control character types: {len(counts)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
