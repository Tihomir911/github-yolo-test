# Python `functools`: reusable function tools

The `functools` module contains helpers for working with callables.

## Common utilities

- `cache`: memoize calls with an unbounded cache.
- `lru_cache`: memoize calls with a configurable size limit.
- `partial`: pre-fill some arguments of a function.
- `wraps`: preserve metadata when writing decorators.
- `reduce`: combine an iterable into one value.

## Example: a decorator

```python
from functools import wraps

def announce(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper
```

Use `wraps` in decorators so tools such as help(), debuggers, and documentation generators see the original function metadata.
