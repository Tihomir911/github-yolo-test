# Python CSV Dictionaries

`csv.DictReader` maps each row to a dictionary using the header row. `csv.DictWriter` writes dictionaries using a declared field order.

```python
import csv

with open("users.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        print(row["username"])
```

## Writing dictionaries

```python
with open("users-out.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["username", "active"])
    writer.writeheader()
    writer.writerow({"username": "ada", "active": True})
```

Validate expected column names and decide how missing or extra fields should be handled. Use explicit encodings and `newline=""` for reliable CSV handling.