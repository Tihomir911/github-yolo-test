# Python Dictionary Merge Patterns

Python dictionaries can be merged with the union operator or unpacking syntax.

```python
defaults = {"theme": "dark", "timeout": 10}
overrides = {"timeout": 5}
settings = defaults | overrides
```

The right-hand mapping takes precedence for duplicate keys. The `|=` operator updates an existing dictionary in place.

For older Python versions, use `{**defaults, **overrides}` or `dict.update()`. Choose the approach that makes precedence clear to readers.