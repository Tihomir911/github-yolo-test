# Python tempfile Module

The `tempfile` module creates temporary files and directories with managed lifetimes.

## Temporary directory

```python
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    print(directory)
    # Work with temporary files here.
```

## Temporary file

```python
from tempfile import TemporaryFile

with TemporaryFile(mode="w+t", encoding="utf-8") as file:
    file.write("temporary data")
    file.seek(0)
    print(file.read())
```

Use context managers so temporary resources are cleaned up. Do not rely on predictable temporary names, and avoid placing sensitive data in temporary locations unless the operating system and application requirements have been considered.