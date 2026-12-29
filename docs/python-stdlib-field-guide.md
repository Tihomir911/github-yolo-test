# Python standard-library field guide

A compact reminder for everyday scripting. All examples use Python's standard library unless noted.

## 1. Paths with `pathlib`

Prefer `Path` over manually joining path strings.

```python
from pathlib import Path

root = Path("data")
root.mkdir(parents=True, exist_ok=True)

for file_path in root.glob("*.txt"):
    print(file_path.name, file_path.stat().st_size, "bytes")
```

Useful methods:

- `Path.exists()` — check whether a path exists.
- `Path.is_file()` / `Path.is_dir()` — inspect the path type.
- `Path.read_text(encoding="utf-8")` — read a text file.
- `Path.write_text(text, encoding="utf-8")` — write a text file.
- `Path.parent` / `Path.suffix` / `Path.stem` — inspect path parts.

## 2. JSON with `json`

```python
import json
from pathlib import Path

config_path = Path("config.json")
config = {"debug": True, "retries": 3}
config_path.write_text(
    json.dumps(config, indent=2),
    encoding="utf-8",
)

loaded = json.loads(config_path.read_text(encoding="utf-8"))
print(loaded["retries"])
```

Use `json.load()` and `json.dump()` when working with an already-open file object.

## 3. Command-line arguments with `argparse`

```python
import argparse

parser = argparse.ArgumentParser(description="Count characters in a string")
parser.add_argument("text", help="Text to inspect")
parser.add_argument("--upper", action="store_true", help="Convert to uppercase")
args = parser.parse_args()

value = args.text.upper() if args.upper else args.text
print(len(value))
```

Run it as `python tool.py "hello world" --upper`.

## 4. Safe subprocess calls

Pass a list of arguments instead of building a shell command string.

```python
import subprocess

result = subprocess.run(
    ["python", "--version"],
    capture_output=True,
    text=True,
    check=True,
)
print(result.stdout or result.stderr)
```

Avoid `shell=True` unless a shell is genuinely required and every input is trusted.

## 5. Logging

Use logging instead of scattering debug `print()` calls through a larger script.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
)

logging.info("Starting task")
logging.warning("A non-fatal issue occurred")
```

## 6. Dataclasses

Dataclasses reduce boilerplate for simple data containers.

```python
from dataclasses import dataclass

@dataclass
class Server:
    hostname: str
    port: int = 22

server = Server("localhost")
print(server.hostname, server.port)
```

## 7. Exceptions

Catch specific exceptions and keep the original cause visible.

```python
from pathlib import Path

try:
    text = Path("notes.txt").read_text(encoding="utf-8")
except FileNotFoundError:
    print("The notes file does not exist.")
except OSError as error:
    print(f"Could not read the file: {error}")
else:
    print(text)
```

## 8. Virtual environments

Create an isolated environment for project dependencies:

```bash
python -m venv .venv
```

Activate it:

- Linux/macOS: `source .venv/bin/activate`
- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`

Then install project packages with `python -m pip install package-name`. Use `python -m pip` to make sure pip belongs to the selected interpreter.

## Quick checklist

- Use `pathlib` for filesystem paths.
- Specify text encodings, usually UTF-8.
- Use `argparse` for command-line interfaces.
- Use `logging` for diagnostics.
- Prefer `subprocess.run([...])` over shell command strings.
- Catch specific exceptions rather than hiding every error.
- Keep project dependencies inside a virtual environment.
