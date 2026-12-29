#!/usr/bin/env python3
"""Print the most frequent words in a UTF-8 text file."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


WORD_PATTERN = re.compile(r"[^\W_]+(?:['’-][^\W_]+)*", re.UNICODE)


def count_words(path: Path) -> Counter[str]:
    """Read a text file and return case-insensitive word frequencies."""
    text = path.read_text(encoding="utf-8")
    words = (word.casefold() for word in WORD_PATTERN.findall(text))
    return Counter(words)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Show the most common words in a UTF-8 text file."
    )
    parser.add_argument("file", type=Path, help="input text file")
    parser.add_argument(
        "-n",
        "--limit",
        type=int,
        default=10,
        help="number of words to display (default: 10)",
    )
    args = parser.parse_args()

    if args.limit < 1:
        parser.error("--limit must be at least 1")

    try:
        counts = count_words(args.file)
    except FileNotFoundError:
        print(f"error: file not found: {args.file}", file=sys.stderr)
        return 1
    except IsADirectoryError:
        print(f"error: expected a file, got a directory: {args.file}", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"error: file is not valid UTF-8: {args.file}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 1

    if not counts:
        print("No words found.")
        return 0

    print(f"Word count: {sum(counts.values())}")
    print(f"Unique words: {len(counts)}")
    print()
    print(f"{'WORD':<24} COUNT")
    print("-" * 32)
    for word, count in counts.most_common(args.limit):
        print(f"{word[:24]:<24} {count}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
