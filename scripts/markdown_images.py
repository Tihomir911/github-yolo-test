#!/usr/bin/env python3
"""List image references in a Markdown document."""
import argparse
import re
from pathlib import Path

IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        text = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    for label, target in IMAGE.findall(text):
        print(f"{label or '[no alt text]'} -> {target.strip()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
