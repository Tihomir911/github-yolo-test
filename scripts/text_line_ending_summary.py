#!/usr/bin/env python3
"""Summarize LF, CRLF, and CR line endings in a file."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = args.file.read_bytes()
    except OSError as error:
        parser.error(str(error))
    crlf = data.count(b"\r\n")
    lf = data.count(b"\n") - crlf
    cr = data.count(b"\r") - crlf
    print(f"CRLF: {crlf}\nLF:   {lf}\nCR:   {cr}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
