# Python Collections Guide

## list
An ordered, mutable sequence. Use it when items may be added, removed, or replaced.

```python
names = ["Ada", "Linus"]
names.append("Guido")
```

## tuple
An ordered, immutable sequence, useful for fixed records and unpacking.

```python
point = (10, 20)
x, y = point
```

## set
A collection of unique hashable values. Membership checks are typically efficient.

```python
unique_ids = set([1, 2, 2, 3])
```

## dict
A mapping from unique hashable keys to values.

```python
ports = {"ssh": 22, "http": 80}
```

Choose the collection based on required ordering, mutability, uniqueness, and lookup behavior.