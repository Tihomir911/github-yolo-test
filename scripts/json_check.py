#!/usr/bin/env python3
"""Validate JSON files and optionally print a formatted copy."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def validate_json(path: Path) -> bool:
    """Return True when the file contains valid JSON."""
    try:
        with path.open("r", encoding="utf-8") as file:
            json.load(file)
    except json.JSONDecodeError as error:
        print(
            f"{path}: invalid JSON at line {error.lineno}, "
            f"column {error.colno}: {error.msg}",
            file=sys.stderr,
        )
        return False
    except OSError as error:
        print(f"{path}: cannot read file: {error}", file=sys.stderr)
        return False

    print(f"{path}: valid JSON")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check JSON syntax without changing the source file."
    )
    parser.add_argument("files", nargs="+", type=Path, help="JSON files to check")
    parser.add_argument(
        "--pretty",
        action="store_true",
        help="print formatted JSON to stdout (does not overwrite files)",
    )
    args = parser.parse_args()

    all_valid = True
    for path in args.files:
        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError as error:
            print(
                f"{path}: invalid JSON at line {error.lineno}, "
                f"column {error.colno}: {error.msg}",
                file=sys.stderr,
            )
            all_valid = False
            continue
        except OSError as error:
            print(f"{path}: cannot read file: {error}", file=sys.stderr)
            all_valid = False
            continue

        print(f"{path}: valid JSON")
        if args.pretty:
            print(json.dumps(data, indent=2, ensure_ascii=False))

    return 0 if all_valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
