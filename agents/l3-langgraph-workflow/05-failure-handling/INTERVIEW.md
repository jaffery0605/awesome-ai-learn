# Interview Assessment — Failure Handling and Fallbacks

## Conceptual questions

### 1. What is the difference between transient and permanent failures?

**Answer:**

### 2. What is the difference between retry and fallback?

**Answer:**

### 3. How does RetryPolicy work in LangGraph?

**Answer:**

### 4. Does max_attempts include the initial invocation?

**Answer:**

### 5. What happens when a LangGraph node exhausts its retry attempts?

**Answer:**

### 6. What is exponential backoff?

**Answer:**

### 7. What is jitter, and why is it important?

**Answer:**

### 8. What is a retry storm?

**Answer:**

### 9. What happens when the provider SDK and application both implement retries?

**Answer:**

### 10. What is the difference between a request timeout and an overall workflow deadline?

**Answer:**

### 11. What is graceful degradation?

**Answer:**

### 12. Why should authentication errors generally not be retried?

**Answer:**

### 13. How would you handle HTTP 429 errors?

**Answer:**

### 14. How would you handle invalid structured output?

**Answer:**

### 15. Does switching to another model from the same provider guarantee availability?

**Answer:**

### 16. What is a circuit breaker, and how is it different from retry?

**Answer:**

### 17. What is idempotency, and why is it important when retrying operations?

**Answer:**

### 18. What is the difference between retrying an LLM invocation and retrying a payment operation?

**Answer:**

### 19. What happens to graph state when a node raises an exception?

**Answer:**

### 20. How would you recover an interrupted workflow after the application restarts?

**Answer:**

## Experiment observations

| Scenario | Primary attempts | Fallback attempts | Final status |
|---|---|---|---|
| Primary success | | | |
| Temporary timeout | | | |
| Primary recovery exhausted | | | |
| Both models unavailable | | | |
| Authentication failure | | | |
| Invalid structured output | | | |

## RetryPolicy experiment

**Configured retry policy:**

**Observed number of attempts:**

**Behaviour after retry exhaustion:**

**Behaviour for permanent failures:**

## Retry delay experiment

| Strategy | Attempts | Total elapsed time |
|---|---|---|
| Immediate retry | | |
| Fixed delay | | |
| Exponential backoff | | |
| Exponential backoff with jitter | | |

**Which strategy would you prefer in production and why?**

## Logging experiment

**What information was recorded?**

**How would you correlate failures with individual tickets?**

**What information should never appear in application logs?**

## Scenario-based interview questions

### Scenario 1

Your primary LLM becomes unavailable during incident classification.

How would you recover without inventing a classification?

**Answer:**

### Scenario 2

Your application receives thousands of HTTP 429 responses during peak traffic.

How would you investigate and resolve the issue?

**Answer:**

### Scenario 3

The classification node succeeds, but the payment specialist fails.

Would you restart the entire workflow or retry only the failed operation?

**Answer:**

### Scenario 4

Your fallback model produces a different classification from the primary model.

How would you ensure consistent behaviour?

**Answer:**

### Scenario 5

The validation model is unavailable, but the specialist recommendation appears correct.

Would you accept the recommendation?

**Answer:**

### Scenario 6

A payment API times out after receiving a transaction request.

Is it safe to retry the request immediately?

**Answer:**

### Scenario 7

Your workflow has a 15-second response-time requirement, but individual model calls have a 10-second timeout.

How would you design the retry and fallback strategy?

**Answer:**

### Scenario 8

The application crashes after classification but before specialized processing.

How would you resume the workflow without repeating completed operations unnecessarily?

**Answer:**

### Scenario 9

Your application retries requests three times, and the underlying provider SDK also retries requests.

How would this affect latency, cost and provider traffic?

**Answer:**

## Learning reflection

- Which failures should be retried?
- When should a fallback model be used?
- When should a workflow escalate instead of attempting recovery?
- How would you prevent cascading failures?
- How would you monitor model availability?
- What additional infrastructure is required for durable workflow recovery?