# Python f-string Formatting Reference

F-strings support expression interpolation and the format mini-language.

```python
name = "Ada"
score = 98.5
print(f"{name}: {score:.1f}")
print(f"{255:#06x}")
print(f"{1234567:,}")
```

Format specifications can control alignment, width, precision, numeric bases, and separators. Use explicit formatting for stable reports and tables. Keep expressions inside f-strings simple; calculate complex values before formatting them.