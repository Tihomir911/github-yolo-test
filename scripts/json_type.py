#!/usr/bin/env python3
"""Report the top-level JSON value type."""
import argparse
import json
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        value = json.loads(args.file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(type(value).__name__)
    if isinstance(value, (dict, list, str)):
        print(f"Length: {len(value)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
