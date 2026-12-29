# Python collections.UserDict

`collections.UserDict` is a wrapper around a regular dictionary designed as a convenient base class for custom mapping behavior.

```python
from collections import UserDict

class UpperKeys(UserDict):
    def __setitem__(self, key, value):
        super().__setitem__(str(key).upper(), value)

settings = UpperKeys()
settings["mode"] = "safe"
print(settings["MODE"])
```

Subclassing UserDict can be easier and safer than subclassing dict directly because the underlying data is available through the `data` attribute and common operations route through the wrapper.

Use it when a custom mapping is needed. For simple records, prefer a dataclass; for ordinary key-value storage, use dict.