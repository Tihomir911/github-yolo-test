# Python heapq Guide

The `heapq` module implements a min-heap using a regular list. The smallest item is always at index zero.

## Basic operations

```python
import heapq

tasks = [8, 3, 5]
heapq.heapify(tasks)
heapq.heappush(tasks, 2)
next_task = heapq.heappop(tasks)
```

## Keep the largest or smallest values

```python
largest = heapq.nlargest(3, values)
smallest = heapq.nsmallest(3, values)
```

## Priority queues

Store tuples such as `(priority, item)` so the heap orders entries by priority. If priorities can tie and payloads are not comparable, include a unique sequence number as a second field.

A heap is useful when repeatedly retrieving the next highest-priority item without sorting the entire collection after every update.
