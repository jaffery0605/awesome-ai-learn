# Interview Assessment — Cyclic Workflows

## Conceptual questions

### 1. What is a cyclic workflow in LangGraph?

**Answer:**

### 2. What is the difference between a cyclic and an acyclic graph?

**Answer:**

### 3. Can a LangGraph node route execution back to itself?

**Answer:**

### 4. How is state maintained between repeated node executions?

**Answer:**

### 5. How can we prevent an infinite loop in LangGraph?

**Answer:**

### 6. What is GraphRecursionError, and when does it occur?

**Answer:**

### 7. What is the difference between max_attempts and recursion_limit?

**Answer:**

### 8. Why should we check application availability before checking the maximum attempt limit?

**Answer:**

### 9. What is the difference between implementing a Python while loop inside a node and creating a cyclic LangGraph workflow?

**Answer:**

### 10. Where would cyclic workflows be useful in real-world applications?

**Answer:**

## Experiment observations

### Experiment 1 — Repeated execution

| Ticket ID | Number of attempts | Final status |
|---|---|---|
| INC007 | | |
| INC008 | | |
| INC009 | | |

**Observation:**

### Experiment 2 — Maximum attempts

**Original maximum attempts:**

**Modified maximum attempts:**

**Final status:**

**Reason:**

### Experiment 3 — Routing precedence

**Original result:**

**Result after changing routing precedence:**

**Reason:**

### Experiment 4 — Recursion limit

**Configured recursion limit:**

**Observed exception:**

**Reason:**

## Learning reflection

- How is this workflow different from Assignment 03?
- What prevents the workflow from running indefinitely?
- How would you extend this workflow to check a real application?
- Why might cyclic workflows be useful when building AI agents?