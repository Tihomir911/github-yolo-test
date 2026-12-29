# pathlib Directory Traversal

Use `Path.iterdir()` for direct children and `Path.rglob()` for recursive matching.

```python
from pathlib import Path

root = Path("src")
for path in sorted(root.rglob("*.py")):
    if path.is_file():
        print(path)
```

Sort results when deterministic output matters. Check file types before opening matches and handle permission errors in directories that may change during traversal.