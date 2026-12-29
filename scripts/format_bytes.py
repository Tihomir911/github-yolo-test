#!/usr/bin/env python3
"""Format a byte count using binary units."""

import argparse


def format_bytes(value: int) -> str:
    amount = float(value)
    for unit in ("B", "KiB", "MiB", "GiB", "TiB", "PiB"):
        if abs(amount) < 1024 or unit == "PiB":
            return f"{amount:.2f} {unit}"
        amount /= 1024
    return f"{amount:.2f} PiB"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bytes", type=int)
    args = parser.parse_args()
    if args.bytes < 0:
        parser.error("byte count must not be negative")
    print(format_bytes(args.bytes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
