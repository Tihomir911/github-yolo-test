#!/usr/bin/env python3
"""Count files and directories below a path."""
import argparse
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path("."))
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error(f"not a directory: {args.directory}")
    files = dirs = 0
    for path in args.directory.rglob("*"):
        if path.is_file():
            files += 1
        elif path.is_dir():
            dirs += 1
    print(f"Files: {files}\nDirectories: {dirs}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
