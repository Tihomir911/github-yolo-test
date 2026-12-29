# Dataclasses vs Named Tuples

Both dataclasses and named tuples provide readable alternatives to loosely structured tuples or dictionaries, but they serve different needs.

## Dataclass

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    active: bool = True
```

A dataclass is a regular class with generated methods. It supports defaults, methods, mutability, and optional immutability with `frozen=True`.

## Named tuple

```python
from typing import NamedTuple

class Point(NamedTuple):
    x: float
    y: float
```

A named tuple is immutable and tuple-compatible. Its fields can be accessed by name while it retains tuple behavior.

## Choosing between them

| Requirement | Better fit |
|---|---|
| Mutable data model | Dataclass |
| Immutable tuple-like record | Named tuple |
| Custom methods and validation | Dataclass |
| Compatibility with tuple unpacking | Named tuple |
| Per-field defaults and factories | Dataclass |

Neither option validates annotated types automatically at runtime. Validate data at application boundaries and choose based on the behavior the model needs.
