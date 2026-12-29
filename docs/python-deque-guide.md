# Python deque Guide

`collections.deque` is a double-ended queue designed for efficient additions and removals at both ends.

```python
from collections import deque

queue = deque(["first", "second"])
queue.append("third")
queue.appendleft("urgent")
item = queue.popleft()
```

## Useful operations

- `append()` and `appendleft()` add at either end.
- `pop()` and `popleft()` remove from either end.
- `rotate(n)` rotates elements.
- `maxlen` can limit the number of retained items.

A deque is useful for queues, sliding windows, and breadth-first search. Use a list when frequent indexed access is more important than operations at both ends.