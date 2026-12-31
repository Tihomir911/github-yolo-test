# Python logging: logger hierarchy

Python loggers form a dotted-name hierarchy.

```python
import logging

logger = logging.getLogger(__name__)
logger.info("Service started")
```

A module-level logger named after `__name__` naturally fits into the package hierarchy.

## Levels

From least to most severe: `DEBUG`, `INFO`, `WARNING`, `ERROR`, and `CRITICAL`.

## Practical guidance

- Configure handlers and formatting near the application entry point.
- Let reusable modules create named loggers but avoid configuring the root logger themselves.
- Use lazy formatting: `logger.debug("Loaded %s records", count)`.
- Avoid logging passwords, tokens, or other secrets.

Propagation lets child loggers pass records to ancestor handlers unless propagation is disabled.
