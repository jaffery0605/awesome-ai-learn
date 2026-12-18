# Interview Assessment — Building Chains

## Conceptual questions

### 1. What is a chain in LangChain?

**Answer:**

### 2. What is LangChain Expression Language (LCEL)?

**Answer:**

### 3. How does the pipe operator work in LangChain?

**Answer:**

### 4. What is a Runnable?

**Answer:**

### 5. What is the difference between RunnableSequence and RunnableParallel?

**Answer:**

### 6. Does RunnableParallel execute operations concurrently?

**Answer:**

### 7. What is RunnableLambda, and when would you use it?

**Answer:**

### 8. What is RunnablePassthrough?

**Answer:**

### 9. What is the difference between RunnablePassthrough and RunnablePassthrough.assign()?

**Answer:**

### 10. What is StrOutputParser, and what does it return?

**Answer:**

### 11. How is data passed between components in an LCEL chain?

**Answer:**

### 12. What happens when the output type of one component does not match the expected input type of the next component?

**Answer:**

### 13. What happens when one branch of RunnableParallel fails?

**Answer:**

### 14. Does parallel execution reduce token consumption or API costs?

**Answer:**

### 15. What is the difference between a LangChain chain and a LangGraph workflow?

**Answer:**

### 16. Can we implement the same pipeline using ordinary Python functions without LangChain?

**Answer:**

## Experiment observations

### Experiment 1 — Manual execution versus LCEL

**Manual implementation:**

**LCEL implementation:**

**Advantages and disadvantages:**

### Experiment 2 — Sequential versus parallel execution

| Execution | Sequential latency | Parallel latency |
|---|---|---|
| Run 1 | | |
| Run 2 | | |
| Run 3 | | |
| Average | | |

**Did parallel execution improve latency?**

**What factors could influence these results?**

### Experiment 3 — Input and output mismatch

**Expected input type:**

**Actual input type:**

**Observed exception:**

**Corrective action:**

### Experiment 4 — Information preservation

**Original incident:**

**Generated summary:**

**Information lost during summarization:**

**Effect on recommendations:**

### Experiment 5 — Parallel branch failure

**Failed branch:**

**Observed exception:**

**Application behaviour:**

**How would you handle this in production?**

### Experiment 6 — Empty input

**Observed behaviour:**

**Was the model invoked?**

## Learning reflection

- When would you prefer sequential execution?
- When would you prefer parallel execution?
- How would you preserve the original input throughout a chain?
- How would you identify the slowest component in a chain?
- How would you handle provider rate limits when multiple branches execute concurrently?
- When would you migrate from a LangChain chain to a LangGraph workflow?
- Is a predefined LCEL pipeline necessarily an AI agent? Explain.