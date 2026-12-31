# Python `sqlite3`: transaction basics

The standard-library `sqlite3` module provides access to SQLite databases.

```python
import sqlite3

with sqlite3.connect("app.db") as connection:
    connection.execute(
        "INSERT INTO notes(title) VALUES (?)",
        ("First note",),
    )
```

The connection context manager commits a successful transaction and rolls it back if an exception escapes the block. It does not close the connection; call `close()` when finished.

Always use placeholders such as `?` for data values. Never concatenate user input into SQL strings. Set `connection.row_factory = sqlite3.Row` when named column access is useful.
