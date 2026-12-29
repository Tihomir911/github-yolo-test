#!/usr/bin/env python3
"""Format JSON read from standard input."""
import argparse
import json
import sys

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sort-keys", action="store_true")
    args = parser.parse_args()
    try:
        value = json.load(sys.stdin)
    except json.JSONDecodeError as error:
        parser.error(f"invalid JSON at line {error.lineno}, column {error.colno}: {error.msg}")
    print(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=args.sort_keys))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
