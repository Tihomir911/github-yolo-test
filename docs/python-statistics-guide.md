# Python statistics Module

The standard-library `statistics` module provides common descriptive statistics for numeric data.

```python
import statistics

values = [4, 7, 7, 9, 12]
print(statistics.mean(values))
print(statistics.median(values))
print(statistics.mode(values))
```

## Common functions

- `mean()`: arithmetic average.
- `median()`: middle value in sorted data.
- `mode()`: most common value.
- `multimode()`: all values tied for highest frequency.
- `stdev()`: sample standard deviation.
- `pstdev()`: population standard deviation.

Choose sample or population functions based on what the data represents. Handle empty inputs and insufficient sample sizes explicitly; statistical functions may raise exceptions for those cases.
