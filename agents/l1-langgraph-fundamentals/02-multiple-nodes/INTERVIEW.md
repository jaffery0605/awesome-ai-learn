# Interview Assessment — Multiple Nodes and State Propagation

## Conceptual questions

### 1. How do multiple nodes communicate in LangGraph?

**Answer:**

### 2. Does every node receive the complete current graph state?

**Answer:**

### 3. What happens when a node returns only a subset of state fields?

**Answer:**

### 4. What happens when two sequential nodes update the same state field?

**Answer:**

### 5. What is NotRequired in TypedDict, and why did we use it?

**Answer:**

### 6. How does LangGraph determine the execution order of nodes?

**Answer:**

### 7. What happens when a node tries to access a state field that has not been populated?

**Answer:**

### 8. Why should we separate a workflow into multiple nodes instead of implementing everything in one node?

**Answer:**

### 9. What is the difference between graph state and a global variable?

**Answer:**

### 10. Does LangGraph automatically maintain a history of every value assigned to a state field?

**Answer:**

## Experiment observations

### Experiment 1 — State propagation

**Input state received by receive_ticket:**

**Input state received by process_ticket:**

**Input state received by finalize_ticket:**

**Observation:**

### Experiment 2 — Partial state updates

**Fields returned by each node:**

**Final state:**

**Observation:**

### Experiment 3 — Change execution order

**Modified execution order:**

**Observed behaviour or exception:**

**Reason:**

### Experiment 4 — Overwrite a state field

**Initial status:**

**Status after receive_ticket:**

**Status after process_ticket:**

**Status after finalize_ticket:**

**Observation:**

## Learning reflection

- What did you learn that was not covered in Assignment 01?
- Why is shared state useful when building complex workflows?
- How would you add another node without changing the responsibilities of existing nodes?