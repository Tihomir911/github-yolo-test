# Python `contextlib.ExitStack`

Use `ExitStack` when the number of context managers is determined dynamically or resources must be registered conditionally.

```python
from contextlib import ExitStack

paths = ["a.txt", "b.txt"]

with ExitStack() as stack:
    files = [stack.enter_context(open(path, encoding="utf-8")) for path in paths]
    contents = [file.read() for file in files]
```

Every entered context manager is exited in reverse order when the stack closes, including when an exception occurs.

Typical uses include opening a variable number of files and registering cleanup callbacks. For a fixed, small number of resources, an ordinary `with` statement is often clearer.
