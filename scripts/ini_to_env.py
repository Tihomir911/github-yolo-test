#!/usr/bin/env python3
"""Print INI settings as shell-style environment assignments."""
import argparse
import configparser
import re
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--prefix", default="APP")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", args.prefix):
        parser.error("prefix must be a valid environment variable prefix")
    config = configparser.ConfigParser()
    try:
        if not config.read(args.file, encoding="utf-8"):
            parser.error(f"could not read {args.file}")
    except (OSError, configparser.Error) as error:
        parser.error(str(error))
    for section in config.sections():
        for key, value in config.items(section):
            name = f"{args.prefix}_{section}_{key}".upper()
            name = re.sub(r"[^A-Z0-9_]", "_", name)
            print(f"{name}={value!r}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
