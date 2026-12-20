# Section B — Predict the output (20 marks)

Predict before executing. Each question: 2 marks for exact output, 2 for reasoning.

## Q1. Repeated keys and first-wins indexing

```python
rows = [("A", 1), ("B", 2), ("A", 3)]
first = {}
for key, value in rows:
    first.setdefault(key, value)
last = dict(rows)
print(first["A"], last["A"])
print(len(first))
```

**Predicted output:**

**Reasoning:**

## Q2. Bounded cache eviction

```python
from functools import lru_cache

@lru_cache(maxsize=2)
def compute(x):
    return x * 10

for x in [1, 2, 1, 3, 2]:
    compute(x)
info = compute.cache_info()
print(info.hits, info.misses, info.currsize)
compute.cache_clear()
print(compute.cache_info().currsize)
```

**Predicted output:**

**Reasoning:**

## Q3. Lazy iteration and consumption

```python
def values():
    for i in range(3):
        print("read", i)
        yield i

g = values()
print("created")
print(next(g))
print(sum(g))
print(list(g))
```

**Predicted output:**

**Reasoning:**

## Q4. Shallow copy and shared objects

```python
records = [{"tags": ["vpn"]}]
copy_records = records.copy()
copy_records[0]["tags"].append("access")
print(records[0]["tags"])
print(records is copy_records)
print(records[0] is copy_records[0])
```

**Predicted output:**

**Reasoning:**

## Q5. Version in the cache key

```python
from functools import lru_cache

@lru_cache(maxsize=4)
def transform(version, text):
    return f"{version}:{text}"

print(transform("v1", "vpn"))
print(transform("v2", "vpn"))
print(transform("v1", "vpn"))
info = transform.cache_info()
print(info.hits, info.misses)
```

**Predicted output:**

**Reasoning:**
