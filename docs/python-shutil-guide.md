# Python shutil Module

The `shutil` module provides high-level file and directory operations.

## Copy files and directories

```python
import shutil

shutil.copy2("source.txt", "backup.txt")
shutil.copytree("project", "project-copy", dirs_exist_ok=True)
```

## Disk usage

```python
usage = shutil.disk_usage(".")
print(usage.total, usage.used, usage.free)
```

Other helpers include `move()`, `rmtree()`, `make_archive()`, and `unpack_archive()`.

Be especially careful with destructive operations such as `rmtree()`. Validate paths, avoid following unexpected user-controlled locations, and ensure backups are available before removing data.