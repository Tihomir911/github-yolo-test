# pathlib resolve and relative_to

`Path.resolve()` produces an absolute path and resolves symbolic links where supported.

```python
from pathlib import Path

root = Path("project").resolve()
candidate = (root / "src" / "main.py").resolve()
print(candidate.relative_to(root))
```

Use `relative_to()` to express a path relative to a known root. It raises ValueError when the path is outside that root.

When handling untrusted paths, resolve them and verify that the result remains inside the intended directory before reading or writing files.