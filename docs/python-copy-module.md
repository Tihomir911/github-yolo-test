# Python copy Module

The `copy` module provides shallow and deep copying for compound objects.

## Shallow copy

A shallow copy creates a new outer object but keeps references to nested objects:

```python
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)
```

Changing a nested list through either reference affects the same nested object.

## Deep copy

A deep copy recursively copies nested objects:

```python
independent = copy.deepcopy(original)
```

Use deep copying only when independent nested state is required; it can be more expensive and may not work for every object. For simple lists and dictionaries, constructors or collection-specific copy methods are often clearer. Consider whether immutable data or explicit reconstruction would be a better design.
