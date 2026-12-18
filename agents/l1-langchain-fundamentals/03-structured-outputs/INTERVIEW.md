# Interview Assessment — Structured Outputs

## Conceptual questions

### 1. What is structured output in an LLM application?

**Answer:**

### 2. Why is structured output important when building AI agents?

**Answer:**

### 3. What is Pydantic, and why do we use it?

**Answer:**

### 4. What is the difference between BaseModel and TypedDict?

**Answer:**

### 5. What is the purpose of Field in Pydantic?

**Answer:**

### 6. What is the difference between Literal and a normal string field?

**Answer:**

### 7. What is the difference between a nullable field and an optional field with a default value?

**Answer:**

### 8. What is the difference between model_validate(), model_dump() and model_dump_json()?

**Answer:**

### 9. What is the difference between JSON parsing and schema validation?

**Answer:**

### 10. What is the difference between JsonOutputParser and PydanticOutputParser?

**Answer:**

### 11. How does with_structured_output() differ from output parsers?

**Answer:**

### 12. What happens when an LLM generates malformed JSON?

**Answer:**

### 13. How would you handle an LLM response that fails schema validation?

**Answer:**

### 14. Can a schema-valid response contain hallucinated information?

**Answer:**

### 15. What is the purpose of include_raw=True in structured output?

**Answer:**

### 16. How would you use structured output for conditional routing in LangGraph?

**Answer:**

## Experiment observations

### Experiment 1 — Pydantic validation

| Invalid input | Exception or behaviour | Reason |
|---|---|---|
| Unsupported category | | |
| Negative affected_users | | |
| Empty summary | | |
| More than three steps | | |
| Missing required field | | |

### Experiment 2 — Compare output approaches

| Parameter | Manual JSON | JsonOutputParser | PydanticOutputParser | Structured output |
|---|---|---|---|---|
| Output type | | | | |
| JSON parsing | | | | |
| Schema validation | | | | |
| Error handling | | | | |
| Implementation complexity | | | | |

### Experiment 3 — Incident classification

| Incident | Expected category | Predicted category | Observation |
|---|---|---|---|
| Dashboard access denied | access | | |
| Payment timeout | payment | | |
| Application unavailable | application | | |
| Notification preferences | general | | |
| Application not working | application | | |

### Experiment 4 — Missing information

**Incident description:**

**Generated affected_users value:**

**Generated error_code value:**

**Did the model invent information?**

### Experiment 5 — Raw structured output

**Raw response:**

**Parsed response:**

**Parsing error:**

## Learning reflection

- Which structured output approach would you prefer in production and why?
- How would you handle a model that does not support native structured output?
- Does successful Pydantic validation guarantee business correctness?
- How would you prevent an incorrect classification from triggering an incorrect downstream action?
- How can structured output simplify conditional routing in LangGraph?