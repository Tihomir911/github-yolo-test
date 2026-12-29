# pathlib Suffix Operations

A path suffix is its final extension, including the leading dot.

```python
from pathlib import Path

path = Path("archive.tar.gz")
print(path.suffix)       # .gz
print(path.suffixes)     # ['.tar', '.gz']
print(path.stem)         # archive.tar
```

Use `with_suffix()` to replace the final suffix:

```python
new_path = path.with_suffix(".zip")
```

Suffixes are naming conventions, not proof of file content. Validate file formats by parsing or inspecting content when correctness or security matters.