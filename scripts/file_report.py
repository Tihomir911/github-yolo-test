#!/usr/bin/env python3
"""Summarize files in a directory without modifying anything."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path


def build_report(root: Path) -> tuple[int, int, Counter[str]]:
    """Return file count, total bytes, and counts grouped by suffix."""
    file_count = 0
    total_bytes = 0
    extensions: Counter[str] = Counter()

    for path in root.rglob("*"):
        if not path.is_file():
            continue

        try:
            size = path.stat().st_size
        except OSError:
            # A file may disappear or become inaccessible during the scan.
            continue

        file_count += 1
        total_bytes += size
        extensions[path.suffix.lower() or "[no extension]"] += 1

    return file_count, total_bytes, extensions


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Count files and report their total size by extension."
    )
    parser.add_argument(
        "directory",
        nargs="?",
        type=Path,
        default=Path("."),
        help="directory to scan (default: current directory)",
    )
    args = parser.parse_args()

    root = args.directory.expanduser()
    if not root.exists():
        parser.error(f"path does not exist: {root}")
    if not root.is_dir():
        parser.error(f"path is not a directory: {root}")

    count, total_bytes, extensions = build_report(root.resolve())

    print(f"Directory: {root.resolve()}")
    print(f"Files:     {count}")
    print(f"Total:     {total_bytes:,} bytes")
    print("\nBy extension:")
    for extension, amount in sorted(extensions.items()):
        print(f"  {extension:18} {amount:>6}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
