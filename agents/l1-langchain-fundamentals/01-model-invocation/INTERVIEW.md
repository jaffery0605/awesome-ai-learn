# Interview Assessment — Model Invocation

## Conceptual questions

### 1. What is LangChain, and why do we use it?

**Answer:**

### 2. Can we interact with an LLM without using LangChain?

**Answer:**

### 3. What is the difference between a completion model and a chat model?

**Answer:**

### 4. What happens internally when we call model.invoke()?

**Answer:**

### 5. What is an AIMessage?

**Answer:**

### 6. What is the difference between response metadata and usage metadata?

**Answer:**

### 7. What are input tokens, output tokens and total tokens?

**Answer:**

### 8. What is temperature, and how does it influence model output?

**Answer:**

### 9. Does temperature zero guarantee deterministic responses?

**Answer:**

### 10. What is the difference between a context window and the maximum output token limit?

**Answer:**

### 11. How would you handle authentication failures, rate limits and model availability issues?

**Answer:**

### 12. Why should API keys be stored in environment variables rather than source code?

**Answer:**

## Experiment observations

### Experiment 1 — Temperature

| Temperature | Response consistency | Factual accuracy | Observations |
|---|---|---|---|
| 0.0 | | | |
| 0.5 | | | |
| 1.0 | | | |

### Experiment 2 — Token usage

| Input type | Input tokens | Output tokens | Total tokens |
|---|---|---|---|
| Short description | | | |
| Long description | | | |

**Observation:**

### Experiment 3 — Input validation

**What happens when an empty description is provided?**

**How did you handle it?**

### Experiment 4 — Failure handling

| Failure scenario | Expected application behaviour |
|---|---|
| Missing API key | |
| Invalid credentials | |
| Rate limit | |
| Network failure | |
| Model unavailable | |

## Learning reflection

- What advantages does LangChain provide over directly calling a model provider's SDK?
- How would you switch to another model provider?
- How would you estimate the cost of processing 1,000 support tickets?
- Can a successful model invocation still produce an incorrect response?
- Is the application we developed an AI agent? Why or why not?