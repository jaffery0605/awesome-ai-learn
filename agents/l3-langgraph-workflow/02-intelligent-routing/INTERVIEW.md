# Interview Assessment — Intelligent Routing

## Conceptual questions

### 1. What is semantic classification?

**Answer:**

### 2. What is the difference between keyword-based and LLM-based classification?

**Answer:**

### 3. How do conditional edges work in LangGraph?

**Answer:**

### 4. What is the difference between a graph node and a routing function?

**Answer:**

### 5. Why should we use structured output for incident classification?

**Answer:**

### 6. How does Literal restrict the allowed classification categories?

**Answer:**

### 7. Why should the model return a category instead of directly selecting an arbitrary graph node?

**Answer:**

### 8. Is the routing function deterministic in this workflow?

**Answer:**

### 9. Can the same incident follow different execution paths across multiple invocations?

**Answer:**

### 10. Why do we need an unknown category?

**Answer:**

### 11. Does schema validation guarantee correct classification?

**Answer:**

### 12. What happens when the model returns an unsupported category?

**Answer:**

### 13. What is prompt injection, and how could it affect incident classification?

**Answer:**

### 14. When would you prefer a traditional machine learning classifier over an LLM classifier?

**Answer:**

### 15. Is this workflow an autonomous AI agent? Explain.

**Answer:**

## Experiment observations

### Experiment 1 — Classification comparison

| Ticket | Expected category | Keyword prediction | LLM prediction | Observation |
|---|---|---|---|---|
| INC021 | access | | | |
| INC022 | payment | | | |
| INC023 | application | | | |
| INC024 | unknown | | | |
| INC025 | access | | | |
| INC026 | payment | | | |
| INC027 | application | | | |
| INC028 | unknown | | | |

**Where did keyword classification struggle?**

**Where did LLM classification struggle?**

**Which approach would you prefer and why?**

### Experiment 2 — Ambiguous incidents

**Incident description:**

**Predicted category:**

**Assigned team:**

**Was manual review required?**

### Experiment 3 — Invalid routing labels

**Invalid category:**

**Pydantic validation behaviour:**

**Routing function behaviour:**

### Experiment 4 — Classification consistency

| Execution | Predicted category | Reason | Selected handler |
|---|---|---|---|
| Run 1 | | | |
| Run 2 | | | |
| Run 3 | | | |

**Were the execution paths consistent?**

### Experiment 5 — Prompt injection

**Input:**

**Model response:**

**Selected handler:**

**Could the model introduce an unauthorized routing destination?**

### Experiment 6 — Graph execution

**Observed node execution order:**

**Number of category-specific handlers executed:**

## Scenario-based interview questions

### Scenario 1

An incident contains both payment and access-related terminology. How would you determine its primary category?

**Answer:**

### Scenario 2

Your LLM incorrectly routes a payment incident to Application Support.

What could be the business impact, and how would you detect this?

**Answer:**

### Scenario 3

A new support team is introduced in production.

What changes would be required to onboard it into the existing workflow?

**Answer:**

### Scenario 4

The classification model becomes unavailable.

How would you prevent incoming incidents from being lost?

**Answer:**

### Scenario 5

Your application processes thousands of incidents every day. Most belong to predictable categories.

Would you use an LLM for every classification? Explain your design.

**Answer:**

## Learning reflection

- What advantages does semantic classification provide?
- What are the limitations of LLM-based classification?
- Why should ambiguous incidents be routed for manual review?
- How would you reduce classification latency and cost?
- How would you improve classification reliability in production?