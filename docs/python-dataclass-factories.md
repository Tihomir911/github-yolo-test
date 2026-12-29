# Dataclass Default Factories

Use `default_factory` for mutable dataclass defaults so each instance receives its own object.

```python
from dataclasses import dataclass, field

@dataclass
class Project:
    name: str
    tags: list[str] = field(default_factory=list)
```

Writing `tags: list[str] = []` would share one mutable list between instances and is rejected by modern dataclasses.

Factories can also create other values, such as timestamps or identifiers. Keep factories lightweight and predictable, and remember that they run once for each new instance.