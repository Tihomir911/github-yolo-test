#!/usr/bin/env python3
"""Count non-separator rows in Markdown tables."""
import argparse
from pathlib import Path

def is_separator(line: str) -> bool:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return bool(cells) and all(cell and set(cell) <= set(":- ") for cell in cells)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    table_rows = [line for line in lines if "|" in line and not is_separator(line)]
    print(f"Markdown table-like rows: {len(table_rows)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
