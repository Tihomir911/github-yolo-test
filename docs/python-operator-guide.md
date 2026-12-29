# Python operator Module

The `operator` module exposes common Python operations as functions.

```python
from operator import itemgetter, attrgetter

rows = [{"name": "Ada", "score": 91}, {"name": "Linus", "score": 88}]
by_score = sorted(rows, key=itemgetter("score"))
```

## Useful functions

- `itemgetter(key)` retrieves an item by index or key.
- `attrgetter(name)` retrieves an attribute.
- `methodcaller(name, ...)` calls a named method.
- `add(a, b)`, `eq(a, b)`, and `contains(a, b)` represent familiar operations.

These helpers are useful with `sorted()`, `min()`, `max()`, and functional pipelines. Prefer a lambda when it makes a complex transformation easier to understand.