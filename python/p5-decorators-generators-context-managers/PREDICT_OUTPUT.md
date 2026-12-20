# Section B — Predict the output (20 marks)

Predict before executing. Each question is worth 4 marks: 2 for output and 2 for reasoning.

## Q1. Generator execution and exhaustion

```python
def numbers():
    print("start")
    yield 2
    print("resume")
    yield 4

g = numbers()
print("created")
print(next(g))
print(list(g))
print(list(g))
```

**Predicted output:**

**Reasoning:**

## Q2. Decorator call order

```python
from functools import wraps

def announce(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("before")
        value = func(*args, **kwargs)
        print("after")
        return value
    return wrapper

@announce
def multiply(a, b):
    print("inside")
    return a * b

print(multiply(3, b=4))
print(multiply.__name__)
```

**Predicted output:**

**Reasoning:**

## Q3. Parameterized decorator and closure

```python
def repeat(n):
    def decorate(func):
        def wrapper():
            for _ in range(n):
                func()
        return wrapper
    return decorate

@repeat(2)
def ping():
    print("ping")

print("ready")
ping()
```

**Predicted output:**

**Reasoning:**

## Q4. Context manager on failure

```python
from contextlib import contextmanager

@contextmanager
def resource():
    print("open")
    try:
        yield "active"
    finally:
        print("close")

try:
    with resource() as value:
        print(value)
        raise ValueError("failed")
except ValueError:
    print("handled")
```

**Predicted output:**

**Reasoning:**

## Q5. Short-circuit iteration

```python
def source():
    for n in range(5):
        print("read", n)
        yield n

g = source()
print(next(g))
print(any(n >= 2 for n in g))
print(list(g))
```

**Predicted output:**

**Reasoning:**
