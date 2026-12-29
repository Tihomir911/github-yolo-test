# argparse Validation Patterns

Use argument types and parser errors to validate command-line input early.

```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--workers", type=int, default=4)
args = parser.parse_args()
if args.workers < 1:
    parser.error("--workers must be positive")
```

For reusable validation, define a function that converts a string or raises `argparse.ArgumentTypeError`. Keep validation close to the command-line boundary, and validate again inside reusable APIs when they can be called from other code.