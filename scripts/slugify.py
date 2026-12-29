#!/usr/bin/env python3
"""Convert text into a simple URL-friendly slug."""
import argparse
import re
import unicodedata

def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", ascii_text.lower())).strip("-")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text")
    args = parser.parse_args()
    print(slugify(args.text))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
