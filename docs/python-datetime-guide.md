# Python datetime Practical Guide

The `datetime` module represents dates, times, and time differences.

## Current time

```python
from datetime import datetime, timezone

now_utc = datetime.now(timezone.utc)
print(now_utc.isoformat())
```

Prefer timezone-aware values for timestamps that cross machine or geographic boundaries.

## Parse and format

```python
from datetime import datetime

value = datetime.strptime("2026-12-29", "%Y-%m-%d")
print(value.strftime("%d.%m.%Y"))
```

## Time differences

```python
from datetime import timedelta

tomorrow = datetime.now() + timedelta(days=1)
```

Use `date` for calendar dates, `time` for time-of-day values, and `timedelta` for durations. Be explicit about time zones when handling events from multiple regions.
