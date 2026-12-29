#!/usr/bin/env python3
"""Report completion percentage for Markdown task lists."""
import argparse
import re
from pathlib import Path

TASK = re.compile(r"^\s*[-*+]\s+\[([ xX])\]\s+")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    states = [m.group(1).lower() == "x" for line in lines if (m := TASK.match(line))]
    done = sum(states)
    percent = 100.0 * done / len(states) if states else 0.0
    print(f"Completed: {done}/{len(states)} ({percent:.1f}%)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
