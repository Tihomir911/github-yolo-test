# Python fractions Module

The `fractions` module represents rational numbers exactly.

```python
from fractions import Fraction

ratio = Fraction(1, 3) + Fraction(1, 6)
print(ratio)       # 1/2
print(float(ratio))
```

Construct fractions from integers or strings when exact values matter. Converting a float to Fraction captures its binary floating-point value, which may produce an unexpected numerator and denominator.

Useful operations include arithmetic, comparison, numerator and denominator access, and limiting a denominator with `limit_denominator()`. Fractions are useful for ratios and exact rational calculations, but may be less convenient than Decimal for fixed-place decimal rules.