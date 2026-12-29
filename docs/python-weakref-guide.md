# Python weakref

The `weakref` module creates references that do not keep an object alive by themselves.

## Basic reference

```python
import weakref

class CacheEntry:
    pass

entry = CacheEntry()
reference = weakref.ref(entry)
print(reference())
```

When no strong references remain, the object may be collected and calling the weak reference returns `None`.

Weak references are useful for caches and observer structures where a reference should not control an object's lifetime. Not every Python object supports weak references; check the type's capabilities before relying on them.