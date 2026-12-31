# Python `enum`: named constant sets

Use enumerations when a value must be selected from a fixed, meaningful set.

```python
from enum import Enum, auto

class Status(Enum):
    PENDING = auto()
    RUNNING = auto()
    DONE = auto()

state = Status.RUNNING
if state is Status.RUNNING:
    print("Work is in progress")
```

## Why use an enum?

- Names communicate intent better than unexplained integers or strings.
- Invalid states are easier to detect.
- Members are compared by identity or equality, not by their display text.

## Practical notes

Use `IntEnum` only when integer compatibility is genuinely required. For string-valued members, consider `StrEnum` (Python 3.11+). Avoid relying on `auto()` values as a persistent external format.
