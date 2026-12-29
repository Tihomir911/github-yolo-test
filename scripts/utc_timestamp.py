#!/usr/bin/env python3
"""Print the current UTC timestamp in ISO 8601 format."""
from datetime import datetime, timezone

def main() -> int:
    print(datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
