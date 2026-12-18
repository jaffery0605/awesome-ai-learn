# Interview Assessment — State Reducers

## Conceptual questions

### 1. What is a reducer in LangGraph, and why is it required?

**Answer:**

### 2. What happens when a state field is updated without a reducer?

**Answer:**

### 3. What is Annotated in Python, and how does LangGraph use it?

**Answer:**

### 4. How does operator.add behave with integers, strings and lists?

**Answer:**

### 5. Why should a node return only newly generated entries when using an additive list reducer?

**Answer:**

### 6. Can different state fields have different reducers?

**Answer:**

### 7. What is a custom reducer? When would you implement one?

**Answer:**

### 8. What is MessagesState in LangGraph?

**Answer:**

### 9. What is the difference between operator.add and add_messages?

**Answer:**

### 10. Does using MessagesState automatically preserve conversation history across independent graph invocations?

**Answer:**

## Experiment observations

### Experiment 1 — Remove the reducer

**History with reducer:**

**History without reducer:**

**Reason:**

### Experiment 2 — Return the entire history

**Expected history:**

**Actual history:**

**Reason for duplication:**

### Experiment 3 — Additive