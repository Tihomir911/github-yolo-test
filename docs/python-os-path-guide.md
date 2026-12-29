# Python os and sys Modules

The `os` and `sys` modules expose operating-system and interpreter information.

## Environment variables

```python
import os

mode = os.environ.get("APP_MODE", "development")
```

Use environment variables for deployment-specific settings. Do not commit credentials or secrets.

## Current working directory

```python
from pathlib import Path

print(Path.cwd())
```

Prefer `pathlib` for filesystem path manipulation, while `os` remains useful for environment variables and process-related operations.

## Command-line arguments and interpreter

```python
import sys

print(sys.argv)
print(sys.version)
print(sys.executable)
```

Use `sys.exit(code)` or return an integer from a `main()` function to communicate process status. Keep platform-specific behavior explicit and test it on the target operating systems.
