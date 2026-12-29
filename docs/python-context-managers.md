# Python Context Managers

A context manager sets up and cleans up a resource around a block of code. The `with` statement ensures cleanup is attempted even when the block raises an exception.

## File example

```python
with open("notes.txt", encoding="utf-8") as file:
    content = file.read()
```

The file is closed when the block exits.

## Multiple resources

```python
with open("input.txt", encoding="utf-8") as source, open(
    "output.txt", "w", encoding="utf-8"
) as destination:
    destination.write(source.read())
```

## Custom context managers

A class can implement `__enter__` and `__exit__`; the standard-library `contextlib` module also provides helpers such as `contextmanager`.

Use context managers for files, locks, temporary resources, and other objects that need predictable cleanup.