#!/usr/bin/env python3
"""List Markdown links found in a document."""
import argparse
import re
from pathlib import Path

LINK = re.compile(r"!??\[([^\]]*)\]\(([^)]+)\)")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        text = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    for label, target in LINK.findall(text):
        print(f"{label.strip() or '[no label]'} -> {target.strip()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
