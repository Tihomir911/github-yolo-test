# Python typing: structural interfaces with Protocol

A `Protocol` describes the operations an object must provide. A class can satisfy the protocol without inheriting from it.

```python
from typing import Protocol

class SupportsClose(Protocol):
    def close(self) -> None: ...

def finish(resource: SupportsClose) -> None:
    resource.close()
```

Any object with a compatible `close` method can be passed to `finish`.

Protocols help describe duck-typed interfaces for static type checkers and reduce coupling to concrete classes. They do not automatically validate arbitrary objects at runtime.
