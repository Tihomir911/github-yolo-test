#!/usr/bin/env python3
"""Convert JSON Lines input into a JSON array on standard output."""
import argparse
import json
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    records = []
    try:
        with args.file.open(encoding="utf-8") as stream:
            for number, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError as error:
                    parser.error(f"line {number}: {error.msg}")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(json.dumps(records, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
