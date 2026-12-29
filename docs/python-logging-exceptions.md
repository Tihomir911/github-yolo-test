# Logging Exceptions in Python

Use `logger.exception()` inside an exception handler when a traceback is useful.

```python
import logging
logger = logging.getLogger(__name__)

try:
    load_settings()
except OSError:
    logger.exception("Could not load settings")
```

Outside an exception handler, use `logger.error()` with `exc_info=True` only when an active exception is available.

Avoid logging the same exception at every layer. Log where the failure can be handled meaningfully, add useful context, and keep credentials or private payloads out of log messages.