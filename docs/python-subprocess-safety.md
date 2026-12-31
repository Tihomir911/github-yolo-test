# Python `subprocess`: safe process execution

Use `subprocess.run` for most one-shot external commands.

```python
import subprocess

result = subprocess.run(
    ["python", "--version"],
    check=True,
    capture_output=True,
    text=True,
    timeout=10,
)
print(result.stdout or result.stderr)
```

## Safer defaults

- Pass an argument list rather than building a shell command string.
- Keep `shell=False`, the default, unless shell features are specifically needed.
- Set a timeout for commands that could hang.
- Use `check=True` when a non-zero exit code should raise `CalledProcessError`.
- Treat output from external programs as untrusted input.

## Error handling

Catch `FileNotFoundError` when the executable may be missing, `TimeoutExpired` for timeouts, and `CalledProcessError` when using `check=True`.
