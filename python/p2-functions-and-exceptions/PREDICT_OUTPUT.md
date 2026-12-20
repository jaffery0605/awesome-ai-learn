# Predict the output — 20 marks

Predict and explain each before running (4 marks each).

## Question 1
```python
def add(x, items=[]):
    items.append(x)
    return items
print(add(1))
print(add(2))
```

## Question 2
```python
x = 10
def f(x):
    x += 5
    return x
print(f(x), x)
```

## Question 3
```python
print({x % 2: x for x in range(5)})
```

## Question 4
```python
def f(*args, **kwargs):
    print(args, kwargs)
f(1, 2, priority="P1")
```

## Question 5
```python
def f():
    try:
        return 1
    finally:
        print("cleanup")
print(f())
```
