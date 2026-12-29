# Python queue Module

The `queue` module provides thread-safe queues for communication between threads.

## Queue types

- `Queue`: first-in, first-out ordering.
- `LifoQueue`: last-in, first-out ordering.
- `PriorityQueue`: retrieves the lowest-priority item first.
- `SimpleQueue`: a simpler unbounded FIFO queue.

```python
from queue import Queue

work = Queue()
work.put("task")
task = work.get()
try:
    process(task)
finally:
    work.task_done()
```

Use blocking timeouts where appropriate so worker threads do not wait forever. Call `task_done()` once for every successful `get()` when using `Queue.join()`. For asynchronous tasks, use `asyncio.Queue` instead.