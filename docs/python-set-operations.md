# Python Set Operations

Sets store unique hashable values and support efficient membership tests.

```python
languages = {"Python", "C++", "Rust"}
favorites = {"Python", "Rust", "Go"}

print(languages & favorites)  # intersection
print(languages | favorites)  # union
print(languages - favorites)  # difference
```

Use sets to remove duplicates, test membership, and compare groups. Sets are unordered, so sort values when deterministic presentation matters. Mutable sets cannot be used as dictionary keys; use frozenset when an immutable set is required.