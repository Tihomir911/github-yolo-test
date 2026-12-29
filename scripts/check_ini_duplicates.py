#!/usr/bin/env python3
"""Validate INI syntax with strict duplicate detection."""
import argparse
import configparser
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    config = configparser.ConfigParser(strict=True)
    try:
        with args.file.open(encoding="utf-8") as stream:
            config.read_file(stream)
    except (OSError, UnicodeError, configparser.Error) as error:
        print(f"Invalid INI: {error}")
        return 1
    print("INI syntax is valid; no duplicate sections or options found.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
