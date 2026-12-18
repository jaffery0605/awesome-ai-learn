# Interview Assessment — Conditional Routing

## Conceptual questions

### 1. What is a conditional edge in LangGraph?

**Answer:**

### 2. What is the difference between add_edge() and add_conditional_edges()?

**Answer:**

### 3. What is the difference between a classification node and a routing function?

**Answer:**

### 4. Does a routing function need to be registered as a graph node? Why?

**Answer:**

### 5. How does LangGraph determine which handler should execute?

**Answer:**

### 6. What is the purpose of the mapping provided to add_conditional_edges()?

**Answer:**

### 7. What happens when a routing function returns an unsupported destination?

**Answer:**

### 8. How can multiple workflow branches converge into a common node?

**Answer:**

### 9. What are the limitations of keyword-based classification?

**Answer:**

### 10. How would you introduce a new incident category without changing the responsibilities of existing handlers?

**Answer:**

## Experiment observations

### Experiment 1 — Execution paths

| Incident ID | Predicted category | Executed handler | Assigned team |
|---|---|---|---|
| INC003 | | | |
| INC004 | | | |
| INC005 | | | |
| INC006 | | | |

**Observation:**

### Experiment 2 — Keyword precedence

**Original classification:**

**Classification after changing precedence:**

**Reason for the change:**

### Experiment 3 — Unsupported routing destination

**Returned routing label:**

**Observed behaviour or exception:**

**Reason:**

### Experiment 4 — Classification limitations

| Description | Actual category | Appropriate category | Reason |
|---|---|---|---|
| I cannot sign in to my account. | | | |
| My account is not locked, but my refund is delayed. | | | |

## Learning reflection

- How is this workflow different from Assignment 02?
- Why is conditional routing useful in real-world applications?
- Can conditional routing work without an LLM?
- What improvements would you suggest for the current classification approach?