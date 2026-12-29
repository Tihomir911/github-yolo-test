# Python statistics Reference

The `statistics` module provides common descriptive statistics.

```python
import statistics
values = [4, 7, 7, 10, 12]
print(statistics.mean(values))
print(statistics.median(values))
print(statistics.mode(values))
```

Other functions include `stdev()`, `variance()`, `median_low()`, and `quantiles()`.

Mean is sensitive to outliers; median is often more representative for skewed distributions. Use specialized scientific libraries for advanced statistical workloads.