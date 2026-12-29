# Python collections.defaultdict

`defaultdict` supplies a default value when a key is first accessed.

```python
from collections import defaultdict

groups = defaultdict(list)
groups["backend"].append("API")
groups["backend"].append("worker")
```

## Common factories

- `list` for grouping values.
- `int` for counting.
- `set` for collecting unique values.

A `defaultdict` creates a value only when a missing key is accessed. Use a normal dictionary when missing keys should remain explicit or when automatic insertion would hide a mistake.