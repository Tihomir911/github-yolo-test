#!/usr/bin/env python3
"""Convert a non-negative integer between bases 2 and 36."""
import argparse
import string

DIGITS = string.digits + string.ascii_uppercase

def convert(number: int, base: int) -> str:
    if number == 0:
        return "0"
    result = []
    while number:
        number, remainder = divmod(number, base)
        result.append(DIGITS[remainder])
    return "".join(reversed(result))

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int)
    parser.add_argument("--base", type=int, default=16)
    args = parser.parse_args()
    if args.number < 0:
        parser.error("number must not be negative")
    if not 2 <= args.base <= 36:
        parser.error("base must be between 2 and 36")
    print(convert(args.number, args.base))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
