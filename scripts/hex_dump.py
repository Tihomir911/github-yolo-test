#!/usr/bin/env python3
"""Print a compact hexadecimal dump of a file."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--limit", type=int, default=256)
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must not be negative")
    try:
        with args.file.open("rb") as stream:
            data = stream.read(args.limit)
    except OSError as error:
        parser.error(str(error))
    for offset in range(0, len(data), 16):
        block = data[offset:offset + 16]
        encoded = " ".join(f"{byte:02x}" for byte in block)
        printable = "".join(chr(byte) if 32 <= byte < 127 else "." for byte in block)
        print(f"{offset:08x}  {encoded:<47}  {printable}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
