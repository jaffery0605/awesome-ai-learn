# Interview Assessment — Model Execution and Concurrency

## Conceptual questions

### 1. What is the difference between invoke() and ainvoke()?

**Answer:**

### 2. What is the difference between batch() and abatch()?

**Answer:**

### 3. Does batch() necessarily send a single API request to the model provider?

**Answer:**

### 4. What is the difference between concurrency and parallelism?

**Answer:**

### 5. What is the difference between synchronous and asynchronous execution?

**Answer:**

### 6. How does asyncio.gather() work?

**Answer:**

### 7. What is asyncio.Semaphore, and why is it required?

**Answer:**

### 8. What is the purpose of max_concurrency in LangChain?

**Answer:**

### 9. Does max_concurrency enforce provider requests-per-minute or tokens-per-minute limits?

**Answer:**

### 10. What is the difference between stream() and astream()?

**Answer:**

### 11. Does streaming reduce the total time required to generate an LLM response?

**Answer:**

### 12. What is Time to First Token (TTFT)?

**Answer:**

### 13. What is the difference between latency and throughput?

**Answer:**

### 14. How can an application process ten requests per second when each individual request takes more than one second?

**Answer:**

### 15. What happens when one request fails during batch execution?

**Answer:**

### 16. What is the purpose of return_exceptions=True?

**Answer:**

### 17. What happens if we execute blocking synchronous code inside an asynchronous function?

**Answer:**

### 18. Does asynchronous execution automatically make CPU-intensive operations faster?

**Answer:**

### 19. What problems can occur if we allow unlimited concurrent LLM requests?

**Answer:**

### 20. How would you determine the appropriate concurrency limit for a production AI application?

**Answer:**

## Experiment observations

### Experiment 1 — Execution approaches

| Approach | Total execution time | Successful tickets | Failed tickets |
|---|---|---|---|
| Sequential | | | |
| Batch | | | |
| Async batch | | | |
| asyncio.gather | | | |

**Observations:**

### Experiment 2 — Concurrency limits

| Maximum concurrency | Total duration | Average individual latency | Throughput |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 6 | | | |

**Does increasing concurrency reduce individual processing latency?**

**Does your latency measurement include waiting time?**

### Experiment 3 — Streaming

| Parameter | Non-streaming | Streaming |
|---|---|---|
| Time to first visible output | | |
| Total response time | | |
| User experience | | |

**Observations:**

### Experiment 4 — Failure handling

**Failed ticket:**

**Behaviour with return_exceptions=False:**

**Behaviour with return_exceptions=True:**

**Were successful results accessible?**

### Experiment 5 — Local simulator

**Configured processing delay:**

**Expected total execution time:**

**Actual execution time:**

**Reason for any difference:**

## Scenario-based interview questions

### Scenario 1

Your application receives 100 concurrent requests, but the model provider supports only a limited number of concurrent operations.

How would you handle this?

**Answer:**

### Scenario 2

One request takes 20 seconds while all other requests complete within two seconds.

How would you investigate this?

**Answer:**

### Scenario 3

Increasing concurrency from 10 to 50 causes more rate-limit errors and higher latency.

What could be the reason?

**Answer:**

### Scenario 4

A batch contains 100 tickets, and five model invocations fail.

How would you retry only the failed tickets?

**Answer:**

## Learning reflection

- When would you use asynchronous execution?
- When would you use batch processing?
- When would you use streaming?
- How would you control API costs during concurrency experiments?
- What additional mechanisms would be required before deploying this application in production?