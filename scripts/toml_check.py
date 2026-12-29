#!/usr/bin/env python3
"""Validate a TOML file using Python 3.11 or newer."""
import argparse
import tomllib
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open("rb") as stream:
            tomllib.load(stream)
    except (OSError, tomllib.TOMLDecodeError) as error:
        print(f"Invalid TOML: {error}")
        return 1
    print("Valid TOML")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
