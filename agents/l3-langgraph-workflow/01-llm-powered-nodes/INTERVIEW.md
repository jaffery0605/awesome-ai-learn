# Interview Assessment — LLM-Powered Nodes

## Conceptual questions

### 1. How do you integrate an LLM into a LangGraph node?

**Answer:**

### 2. What is the difference between a deterministic node and an LLM-powered node?

**Answer:**

### 3. Why should we avoid using an LLM for operations that can be implemented using ordinary Python?

**Answer:**

### 4. Why should the model be initialized outside the node?

**Answer:**

### 5. What is dependency injection, and how is it useful in LangGraph?

**Answer:**

### 6. Can a LangGraph node invoke a LangChain chain?

**Answer:**

### 7. Why should an LLM-powered node use structured output?

**Answer:**

### 8. What is the difference between TypedDict and Pydantic BaseModel?

**Answer:**

### 9. Why are we converting the Pydantic object into a dictionary before storing it in the state?

**Answer:**

### 10. Can a deterministic workflow contain non-deterministic components?

**Answer:**

### 11. Does setting temperature to zero guarantee identical model responses?

**Answer:**

### 12. What happens when an LLM invocation fails inside a graph node?

**Answer:**

### 13. What happens if the LLM generates schema-valid but factually incorrect information?

**Answer:**

### 14. Is every LLM-powered LangGraph workflow an AI agent?

**Answer:**

### 15. How would you identify which graph node consumes the most time and tokens?

**Answer:**

## Experiment observations

### Experiment 1 — Execution consistency

| Execution | Node execution order | Generated summary | Observations |
|---|---|---|---|
| Run 1 | | | |
| Run 2 | | | |
| Run 3 | | | |

**Was the graph execution path deterministic?**

**Were the generated responses identical?**

### Experiment 2 — Structured information extraction

| Ticket | Error code | Affected application | Affected users |
|---|---|---|---|
| INC018 | | | |
| INC019 | | | |
| INC020 | | | |

**Did the model invent unavailable information?**

### Experiment 3 — Invalid input

**Input:**

**Observed exception:**

**Was the LLM invoked?**

### Experiment 4 — Model failure

**Failed node:**

**Observed exception:**

**Did finalize_ticket execute?**

**How would you handle this failure in production?**

### Experiment 5 — Deterministic processing

**Which nodes require an LLM?**

**Which nodes do not require an LLM?**

**What would happen to cost and latency if every node invoked an LLM?**

## Scenario-based interview questions

### Scenario 1

An LLM extracts an affected-user count of 500 even though the incident description does not contain that information.

How would you identify and prevent this issue?

**Answer:**

### Scenario 2

A model invocation takes ten seconds, but all other graph nodes execute within milliseconds.

How would you investigate and optimize the workflow?

**Answer:**

### Scenario 3

The model provider becomes unavailable while the graph is executing.

What happens to the current workflow, and how would you improve its reliability?

**Answer:**

## Learning reflection

- What benefits does LangGraph provide over ordinary Python function calls?
- Is LangGraph necessary for every LLM application?
- How would you decide which operations should be deterministic?
- How can structured outputs simplify downstream processing?
- What additional components would be required to make this workflow production-ready?