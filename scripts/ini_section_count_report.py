#!/usr/bin/env python3
"""Count options in each INI section."""
import argparse
import configparser
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    config = configparser.ConfigParser()
    try:
        if not config.read(args.file, encoding="utf-8"):
            parser.error(f"could not read {args.file}")
    except (OSError, configparser.Error) as error:
        parser.error(str(error))
    total = 0
    for section in config.sections():
        count = len(config.options(section))
        print(f"{section}: {count}")
        total += count
    print(f"Total options: {total}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
