# Iterators and Generators

An iterable can provide an iterator. An iterator returns one item at a time through `next()`.

## Iteration protocol

```python
values = [10, 20, 30]
iterator = iter(values)
print(next(iterator))
```

A `for` loop handles iterator creation and exhaustion automatically.

## Generator functions

A function containing `yield` produces values lazily:

```python
def countdown(start: int):
    while start > 0:
        yield start
        start -= 1
```

## Why use generators?

- Process large inputs incrementally.
- Avoid building an entire result list.
- Express pipelines clearly.

Generators are consumed as they are iterated. If values must be traversed repeatedly, materialize them deliberately, for example with `list(generator)`.