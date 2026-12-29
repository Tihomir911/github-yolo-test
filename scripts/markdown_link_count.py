#!/usr/bin/env python3
"""Count inline Markdown links and images in a document."""
import argparse
import re
from pathlib import Path

LINK = re.compile(r"(?<!!)\[[^\]]*\]\([^)]+\)")
IMAGE = re.compile(r"!\[[^\]]*\]\([^)]+\)")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        content = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(f"Links:  {len(LINK.findall(content))}")
    print(f"Images: {len(IMAGE.findall(content))}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
