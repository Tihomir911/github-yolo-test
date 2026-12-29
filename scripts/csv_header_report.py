#!/usr/bin/env python3
"""Print column names from a CSV header."""
import argparse
import csv
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as stream:
            headers = next(csv.reader(stream), [])
    except (OSError, UnicodeError, csv.Error) as error:
        parser.error(str(error))
    for index, name in enumerate(headers, 1):
        print(f"{index}: {name}")
    print(f"Columns: {len(headers)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
