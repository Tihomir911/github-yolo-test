# Python `itertools`: practical recipes

`itertools` provides memory-efficient building blocks for iterator pipelines.

## Useful tools

- `chain(a, b)`: iterate over multiple inputs as one stream.
- `islice(items, start, stop, step)`: take a slice without materializing it.
- `batched(items, n)` (Python 3.12+): group values into fixed-size tuples.
- `pairwise(items)`: yield adjacent pairs.
- `product(a, b)`: Cartesian product.
- `combinations(items, n)`: choose distinct positions without regard to order.

## Examples

```python
from itertools import batched, pairwise

values = [10, 20, 30, 40, 50]
print(list(pairwise(values)))
print(list(batched(values, 2)))
```

## Important detail

Most itertools functions return lazy iterators. They are consumed as you loop over them; convert to `list` only when you really need all results at once.
