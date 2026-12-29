# Python Collections Cheat Sheet

A practical guide to choosing and using Python's built-in collection types and the most useful tools from `collections`.

## Built-in types

| Type | Ordered | Mutable | Allows duplicates | Typical use |
|---|---:|---:|---:|---|
| `list` | Yes | Yes | Yes | Sequence that changes |
| `tuple` | Yes | No | Yes | Fixed record or sequence |
| `dict` | Yes (insertion order) | Yes | Keys: no | Key-value lookup |
| `set` | No guaranteed order | Yes | No | Membership and uniqueness |
| `frozenset` | No guaranteed order | No | No | Immutable set-like key |

## Choosing a collection

- Use a `list` when order and indexed access matter.
- Use a `tuple` for a fixed group of values.
- Use a `dict` when values are identified by keys.
- Use a `set` to remove duplicates or test membership efficiently.
- Use a `deque` for efficient additions and removals at both ends.

## Useful tools from collections

### Counter

Count hashable values:

```python
from collections import Counter

words = ["red", "blue", "red", "green", "blue", "red"]
counts = Counter(words)

print(counts["red"])       # 3
print(counts.most_common(2))
```

### defaultdict

Create a default value when a key is first accessed:

```python
from collections import defaultdict

groups = defaultdict(list)
groups["fruit"].append("apple")
groups["fruit"].append("pear")
```

### deque

Use a double-ended queue for queue-like workflows:

```python
from collections import deque

queue = deque(["first", "second"])
queue.append("third")
current = queue.popleft()
```

### namedtuple

Create lightweight tuple-based records with named fields:

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
origin = Point(0, 0)
print(origin.x, origin.y)
```

## Common operations

```python
items = [3, 1, 3, 2]

unique = set(items)
ordered_unique = list(dict.fromkeys(items))
frequency = {value: items.count(value) for value in unique}
```

For large inputs, prefer `Counter(items)` over repeatedly calling `list.count()`.

## Complexity reminders

Typical average-case costs for built-in hash collections:

| Operation | list | dict / set |
|---|---:|---:|
| Membership test | O(n) | O(1) average |
| Append to end | O(1) amortized | — |
| Lookup by key | — | O(1) average |
| Remove arbitrary value | O(n) | O(1) average |

These are general expectations, not guarantees for every input or implementation.

## Practical advice

1. Choose the type that expresses the data model clearly.
2. Do not rely on set iteration order.
3. Use immutable keys in dictionaries and members in sets.
4. Prefer comprehensions for simple transformations.
5. Use `collections` when it makes intent clearer than manual bookkeeping.
