# Section B — Predict the output (20 marks)

Predict without executing first. Each question is worth 4 marks: 2 for exact output, 2 for reasoning. Then run the snippet to confirm.

## Q1. Abstract classes

```python
from abc import ABC, abstractmethod

class Formatter(ABC):
    @abstractmethod
    def format(self, value):
        pass

class JsonFormatter(Formatter):
    pass

try:
    JsonFormatter()
    print("created")
except TypeError:
    print("cannot instantiate")
```

**Predicted output:**

**Reasoning:**

## Q2. Substitution and overriding

```python
class Processor:
    def process(self, value):
        return value + 1

class DoubleProcessor(Processor):
    def process(self, value):
        return value * 2

def run(processor):
    print(processor.process(3))

run(Processor())
run(DoubleProcessor())
```

**Predicted output:**

**Reasoning:**

## Q3. Dependency injection and shared mutable state

```python
class Sender:
    def __init__(self):
        self.sent = []

    def send(self, text):
        self.sent.append(text)

class Reporter:
    def __init__(self, sender):
        self.sender = sender

shared = Sender()
first = Reporter(shared)
second = Reporter(shared)
first.sender.send("a")
second.sender.send("b")
print(first.sender.sent)
print(first.sender is second.sender)
```

**Predicted output:**

**Reasoning:**

## Q4. Factory callable versus instance

```python
class Worker:
    def __init__(self):
        self.count = 0

registry = {"worker": Worker}
a = registry["worker"]()
b = registry["worker"]()
a.count += 1
print(a.count, b.count)
print(a is b)
```

**Predicted output:**

**Reasoning:**

## Q5. Adapter delegation

```python
class Legacy:
    def lookup(self, key):
        return {"value": key.upper()}

class Adapter:
    def __init__(self, backend):
        self.backend = backend

    def get(self, key):
        return self.backend.lookup(key)["value"]

obj = Adapter(Legacy())
print(obj.get("vpn"))
print(type(obj.get("vpn")).__name__)
```

**Predicted output:**

**Reasoning:**
