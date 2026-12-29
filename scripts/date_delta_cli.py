#!/usr/bin/env python3
"""Calculate days between two ISO dates."""
import argparse
from datetime import date

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start")
    parser.add_argument("end")
    args = parser.parse_args()
    try:
        start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    except ValueError as error:
        parser.error(str(error))
    print((end - start).days)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
