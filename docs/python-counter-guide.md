# Python collections.Counter

`Counter` is a dictionary subclass for counting hashable objects.

```python
from collections import Counter

counts = Counter(["red", "blue", "red"])
print(counts["red"])          # 2
print(counts.most_common(1))  # [('red', 2)]
```

## Common patterns

- Construct from an iterable or mapping.
- Use `update()` to add counts.
- Use `subtract()` to subtract counts.
- Use `most_common(n)` to retrieve frequent elements.
- Use `elements()` to iterate according to positive counts.

Counters are useful for frequency analysis, inventory summaries, and comparing collections. Missing keys return zero rather than raising `KeyError`.