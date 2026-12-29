# Python concurrent.futures

The `concurrent.futures` module provides a high-level interface for running work in thread or process pools.

## Thread pool

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(fetch_item, item_ids))
```

## Process pool

```python
from concurrent.futures import ProcessPoolExecutor

with ProcessPoolExecutor() as executor:
    results = list(executor.map(calculate, values))
```

Thread pools are commonly useful for I/O-bound tasks; process pools can use multiple CPU cores for CPU-bound Python work. Keep worker functions importable, choose a sensible worker count, and handle exceptions raised when retrieving future results.