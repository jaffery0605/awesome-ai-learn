# Interview Assessment — Graph Debugging and Visualization

## Conceptual questions

### 1. What is the difference between invoke() and stream() in LangGraph?

**Answer:**

### 2. What is the difference between updates and values stream modes?

**Answer:**

### 3. How would you identify which nodes executed during a workflow?

**Answer:**

### 4. How would you visualize a LangGraph workflow?

**Answer:**

### 5. What happens when a node raises an unhandled exception?

**Answer:**

### 6. How would you identify the cause of an incorrect routing decision?

**Answer:**

### 7. What is the difference between logging and using print statements?

**Answer:**

### 8. What are the different logging levels in Python?

**Answer:**

### 9. Does streaming automatically persist intermediate graph states?

**Answer:**

### 10. How would you investigate a workflow that is unexpectedly running in a loop?

**Answer:**

## Experiment observations

### Experiment 1 — Invoke

**Final output:**

**Observation:**

### Experiment 2 — Stream updates

**Execution sequence:**

**Sample node update:**

**Observation:**

### Experiment 3 — Stream values

**Sample state snapshot:**

**Difference from updates mode:**

### Experiment 4 — Graph visualization

**Generated Mermaid definition:**

**Explanation of the execution paths:**

### Experiment 5 — Node failure

**Failed node:**

**Exception:**

**Last successfully completed node:**

**Were subsequent nodes executed?**

**How was the failure handled?**

### Experiment 6 — Incorrect routing

**Expected routing decision:**

**Actual routing decision:**

**Root cause:**

**Corrective action:**

## Learning reflection

- Which execution mode would you prefer for debugging and why?
- How can logs help investigate production failures?
- What additional information would you capture in a production workflow?
- Can you independently build, visualize and debug a LangGraph workflow?