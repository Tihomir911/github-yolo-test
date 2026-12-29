# Python enumerate and zip

Use `enumerate()` when a loop needs both an item and its position.

```python
for index, name in enumerate(names, start=1):
    print(index, name)
```

Use `zip()` to iterate over multiple iterables together.

```python
for name, score in zip(names, scores):
    print(name, score)
```

By default, zip stops at the shortest iterable. Use `zip(..., strict=True)` on Python 3.10+ when unequal lengths should raise an error. These helpers make loops clearer than manual index management.