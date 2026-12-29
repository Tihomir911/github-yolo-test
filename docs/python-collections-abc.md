# Python collections.abc

The `collections.abc` module defines abstract base classes for common container and iterator interfaces.

## Examples

- `Iterable`: can produce an iterator.
- `Iterator`: produces values through `next()`.
- `Mapping`: read-only key-value interface.
- `MutableMapping`: mapping with mutation operations.
- `Sequence`: ordered indexed collection.
- `Callable`: object that can be called.

Use these abstractions for type annotations and runtime interface checks when the behavior matters more than a concrete implementation. Prefer protocols for structural typing in many modern type-checked codebases.