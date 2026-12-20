# Interview Assessment — Response Validation and Gating

## Conceptual questions

### 1. What is a gating mechanism in an AI workflow?

**Answer:**

### 2. What are guardrails in Generative AI applications?

**Answer:**

### 3. What is the difference between schema validation and factual validation?

**Answer:**

### 4. What is LLM-as-a-Judge?

**Answer:**

### 5. Can an LLM-based validator guarantee that a generated response is correct?

**Answer:**

### 6. What is groundedness?

**Answer:**

### 7. What is the difference between groundedness, relevance and correctness?

**Answer:**

### 8. Why should mandatory business rules be implemented using deterministic logic?

**Answer:**

### 9. Why should an LLM not be allowed to override mandatory business policies?

**Answer:**

### 10. What is fail-open versus fail-closed behaviour?

**Answer:**

### 11. Why should we skip semantic validation when a mandatory business rule has already failed?

**Answer:**

### 12. What are the limitations of model-generated confidence scores?

**Answer:**

### 13. Why are approved action identifiers useful?

**Answer:**

### 14. Can a valid action identifier contain an unsafe natural-language explanation?

**Answer:**

### 15. Can the same model be used for generation and validation? What are the limitations?

**Answer:**

### 16. What is the difference between runtime response validation and offline evaluation?

**Answer:**

### 17. What is the difference between escalation and Human-in-the-Loop approval?

**Answer:**

### 18. How does adding a validation node affect latency and cost?

**Answer:**

## Experiment observations

| Scenario | Business validation | Semantic validation | Final decision |
|---|---|---|---|
| Safe recommendation | | | |
| Financial risk | | | |
| Unsupported action | | | |
| Hallucinated information | | | |
| Conflicting recommendation | | | |
| Validator unavailable | | | |
| Attempted policy override | | | |

### Business rule validation

**Which rules were violated?**

**Could the LLM override the violations?**

### Semantic validation

**Which unsupported claims were detected?**

**Did the validator miss any incorrect claims?**

### Failure handling

**What happened when the validator was unavailable?**

**Why was escalation preferred?**

### Execution inspection

**How many logical LLM calls were required for an accepted recommendation?**

**How many were required when business validation failed?**

## Scenario-based interview questions

### Scenario 1

Your agent recommends retrying a payment that may already have been processed.

What could be the business impact, and how would you prevent it?

**Answer:**

### Scenario 2

The generated response is valid JSON and passes Pydantic validation, but contains incorrect information.

How would you detect this?

**Answer:**

### Scenario 3

Your generation model and validation model both agree on an incorrect recommendation.

How would you improve the architecture?

**Answer:**

### Scenario 4

The gating mechanism escalates too many incidents, increasing manual workload.

How would you investigate and improve it without compromising safety?

**Answer:**

### Scenario 5

A business policy changes while the application is running in production.

How would you introduce the updated policy safely?

**Answer:**

### Scenario 6

The validation node introduces an additional three seconds of latency.

How would you optimize the workflow?

**Answer:**

### Scenario 7

The LLM validator is unavailable, but the specialist response appears correct.

Would you accept the recommendation? Explain your decision.

**Answer:**

## Learning reflection

- Which validations should be deterministic?
- Which validations benefit from an LLM?
- What are the limitations of LLM-based validation?
- How would you measure the effectiveness of a gating mechanism?
- How would you balance automation, business risk and manual review workload?
- What additional safeguards are required before allowing real tool execution?