# ChainMap Configuration Recipes

`collections.ChainMap` combines mappings into one lookup view without copying them.

```python
from collections import ChainMap

defaults = {"theme": "dark", "timeout": 10}
environment = {"timeout": 5}
settings = ChainMap(environment, defaults)
```

Lookups search mappings from first to last. Writes affect only the first mapping.

This is useful for layered configuration: command-line values can override environment settings, which override defaults. The underlying mappings remain shared, so later changes are visible through the ChainMap.