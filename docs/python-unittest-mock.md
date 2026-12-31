# Python `unittest.mock`: isolate dependencies

Mocks replace or observe dependencies during a test.

```python
from unittest.mock import Mock

sender = Mock()
sender.send("hello")

sender.send.assert_called_once_with("hello")
```

## Useful tools

- `Mock`: configurable fake object.
- `MagicMock`: mock with common magic methods.
- `patch`: temporarily replace a name.
- `call_args_list`: inspect calls made to a mock.

Patch a dependency where the code under test looks it up, which is often the importing module rather than the original library. Prefer testing observable behavior over asserting every internal call.
