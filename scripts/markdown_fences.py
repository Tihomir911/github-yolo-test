#!/usr/bin/env python3
"""Check whether Markdown files have balanced fenced code blocks."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path("."))
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error(f"not a directory: {args.directory}")
    errors = 0
    for path in sorted(args.directory.rglob("*.md")):
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            continue
        opened = False
        marker = ""
        for number, line in enumerate(lines, 1):
            stripped = line.lstrip()
            if not opened and (stripped.startswith("```") or stripped.startswith("~~~")):
                marker = stripped[:3]
                opened = True
            elif opened and stripped.startswith(marker) and stripped.strip(marker + " " + "\t") == "":
                opened = False
        if opened:
            print(f"{path}: unclosed code fence")
            errors += 1
    print(f"Files with unclosed fences: {errors}")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
