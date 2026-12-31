# Python collections: UserList and UserString

`collections.UserList` and `collections.UserString` are wrapper classes designed for easier customization of list-like and string-like behavior.

```python
from collections import UserList

class UniqueList(UserList):
    def append(self, item):
        if item not in self.data:
            super().append(item)

values = UniqueList([1, 2])
values.append(2)
values.append(3)
assert values == [1, 2, 3]
```

Subclassing built-in `list` or `str` can be surprising because some operations may bypass overridden methods or return plain built-in objects. Wrapper classes expose the underlying data and provide a more predictable customization point.

Choose composition instead when a custom collection does not need to behave like a full list or string.
