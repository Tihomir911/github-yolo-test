#!/usr/bin/env python3
"""Convert an INI file to JSON on standard output."""
import argparse
import configparser
import json
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    config = configparser.ConfigParser()
    try:
        if not config.read(args.file, encoding="utf-8"):
            parser.error(f"could not read: {args.file}")
    except (OSError, configparser.Error) as error:
        parser.error(str(error))
    data = {section: dict(config.items(section)) for section in config.sections()}
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
