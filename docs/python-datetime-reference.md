# Python datetime Reference

The `datetime` module represents dates and times.

```python
from datetime import datetime, timezone
print(datetime.now(timezone.utc).isoformat())
```

Prefer timezone-aware datetimes for real moments in time. Naive datetimes do not identify a timezone and can be ambiguous around daylight-saving transitions.

Core types include `date`, `time`, `datetime`, and `timedelta`. Use `strftime()` to format and `strptime()` to parse known formats.