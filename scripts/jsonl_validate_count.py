#!/usr/bin/env python3
"""Validate JSON Lines and summarize valid and invalid records."""
import argparse
import json
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    valid = invalid = 0
    try:
        with args.file.open(encoding="utf-8") as stream:
            for number, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                try:
                    json.loads(line)
                    valid += 1
                except json.JSONDecodeError as error:
                    print(f"{number}: {error.msg}")
                    invalid += 1
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(f"Valid: {valid}; invalid: {invalid}")
    return 1 if invalid else 0

if __name__ == "__main__":
    raise SystemExit(main())
