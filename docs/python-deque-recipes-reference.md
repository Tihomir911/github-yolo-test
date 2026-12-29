# Practical deque Recipes

A deque supports efficient operations at both ends.

```python
from collections import deque
recent = deque(maxlen=5)
for event in events:
    recent.append(event)
```

A bounded deque automatically discards items from the opposite end when full. This is useful for recent-event buffers and rolling windows.

For breadth-first traversal, append discovered nodes to the right and remove the next node with `popleft()`. Use a list when frequent indexed access is the main requirement.