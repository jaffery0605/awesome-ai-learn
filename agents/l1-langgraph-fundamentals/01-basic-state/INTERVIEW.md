# Interview Assessment — Basic LangGraph Workflow

## Conceptual questions

### 1. What is LangGraph, and why is it used?

**Answer:**

### 2. What is state in LangGraph?

**Answer:**

### 3. What is TypedDict? Does it perform runtime validation?

**Answer:**

### 4. What is the difference between a node and an edge?

**Answer:**

### 5. What is the purpose of START and END?

**Answer:**

### 6. Why do we need to compile a graph?

**Answer:**

### 7. What happens when we invoke a compiled graph?

**Answer:**

### 8. Does a LangGraph node always require an LLM?

**Answer:**

## Implementation-based questions

### 9. What happens to the remaining state fields when your node returns only the updated status?

**Answer:**

### 10. What is the difference between directly calling process_ticket() and executing it through a LangGraph workflow?

**Answer:**

## Experiment observations

### Experiment 1 — Change the input ticket

**Input:**

**Output:**

**Observation:**

### Experiment 2 — Return only the updated status

**Output:**

**Observation:**

### Experiment 3 — Add a print statement inside the node

**Observation:**

## Learning reflection

- What did you learn from this assignment?
- Which concept was difficult to understand?
- Can you build a similar graph without referring to your existing implementation?