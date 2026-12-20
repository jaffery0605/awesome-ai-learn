# Predict the output (20 marks)
Predict before running; explain each result.
## Question 1
```python
class Ticket:
    history = []
a = Ticket()
b = Ticket()
a.history.append("open")
print(b.history)
```
Answer and reasoning: 
## Question 2
```python
class Ticket:
    priority = "P3"
a = Ticket()
b = Ticket()
a.priority = "P1"
print(a.priority, b.priority, Ticket.priority)
```
Answer and reasoning: 
## Question 3
```python
class Base:
    @classmethod
    def create(cls):
        return cls()
class Child(Base):
    pass
print(type(Child.create()).__name__)
```
Answer and reasoning: 
## Question 4
```python
class Base:
    def team(self):
        return "General"
class Child(Base):
    def team(self):
        return super().team() + " Support"
print(Child().team())
```
Answer and reasoning: 
## Question 5
```python
class Ticket:
    @property
    def status(self):
        return "open"
t = Ticket()
try:
    t.status = "closed"
except AttributeError:
    print(t.status)
```
Answer and reasoning:
