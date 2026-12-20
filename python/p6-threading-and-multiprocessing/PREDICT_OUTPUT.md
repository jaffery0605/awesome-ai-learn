# Section B — Predict the output (20 marks)

Predict without executing first. Each is worth 4 marks: 2 for output, 2 for reasoning. Where scheduling can vary, explain what is guaranteed.

## Q1. Thread start and join

```python
import threading

values = []

def task():
    values.append("worker")

thread = threading.Thread(target=task)
print(values)
thread.start()
thread.join()
print(values)
```

**Predicted output:**

**Reasoning:**

## Q2. Executor map order

```python
from concurrent.futures import ThreadPoolExecutor

def transform(n):
    return n * 2

with ThreadPoolExecutor(max_workers=2) as pool:
    print(list(pool.map(transform, [3, 1, 2])))
```

**Predicted output:**

**Reasoning:**

## Q3. Future exceptions

```python
from concurrent.futures import ThreadPoolExecutor

def fail():
    raise ValueError("bad request")

with ThreadPoolExecutor(max_workers=1) as pool:
    future = pool.submit(fail)
    try:
        future.result()
    except ValueError as exc:
        print(type(exc).__name__, str(exc))
print("finished")
```

**Predicted output:**

**Reasoning:**

## Q4. Shared state with a lock

```python
import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(100):
        with lock:
            counter += 1

a = threading.Thread(target=increment)
b = threading.Thread(target=increment)
a.start()
b.start()
a.join()
b.join()
print(counter)
```

**Predicted output:**

**Reasoning:**

## Q5. Completion order is not submission order

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

def identity(n):
    return n

with ThreadPoolExecutor(max_workers=2) as pool:
    futures = [pool.submit(identity, n) for n in [1, 2, 3]]
    values = [future.result() for future in as_completed(futures)]
print(sorted(values))
print(len(values))
```

**Predicted output:**

**Reasoning:**
