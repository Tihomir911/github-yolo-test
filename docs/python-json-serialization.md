# Python JSON Serialization

The `json` module converts compatible Python values to and from JSON text.

```python
import json

payload = {"name": "Ada", "active": True}
text = json.dumps(payload, ensure_ascii=False, indent=2)
restored = json.loads(text)
```

Use `dump()` and `load()` for file objects. JSON supports objects, arrays, strings, numbers, booleans, and null; it does not directly preserve arbitrary Python classes or tuples.

Validate external data after parsing. JSON syntax validity does not guarantee that required fields, types, or application constraints are satisfied.