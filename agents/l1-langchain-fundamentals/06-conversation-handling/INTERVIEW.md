# Interview Assessment — Conversation Handling and Context Management

## Conceptual questions

### 1. Are ordinary LLM invocations stateful or stateless?

**Answer:**

### 2. How does an LLM remember previous conversation turns?

**Answer:**

### 3. What is the difference between conversation history and a context window?

**Answer:**

### 4. What is MessagesPlaceholder?

**Answer:**

### 5. What is InMemoryChatMessageHistory?

**Answer:**

### 6. What is RunnableWithMessageHistory, and what problem does it solve?

**Answer:**

### 7. What is the purpose of a session identifier?

**Answer:**

### 8. How would you maintain independent conversations for multiple users?

**Answer:**

### 9. Is the entire conversation history sent to the LLM on every invocation?

**Answer:**

### 10. How does increasing conversation history affect token consumption, latency and cost?

**Answer:**

### 11. What happens when the supplied context exceeds the model's supported context window?

**Answer:**

### 12. What is message trimming, and why is it required?

**Answer:**

### 13. What is the difference between message-based and token-based trimming?

**Answer:**

### 14. What is the difference between short-term and long-term memory?

**Answer:**

### 15. What happens to in-memory conversation history when the application restarts?

**Answer:**

### 16. How would you persist conversation history in production?

**Answer:**

### 17. What is the difference between conversation history and the Key-Value (KV) cache?

**Answer:**

### 18. Does maintaining a session identifier guarantee user authentication and authorization?

**Answer:**

### 19. What problems could occur when two concurrent requests modify the same conversation history?

**Answer:**

### 20. How does LangChain message history differ from LangGraph checkpointing?

**Answer:**

## Experiment observations

### Experiment 1 — Stateless versus multi-turn execution

**Response without history:**

**Response with history:**

**Reason for the difference:**

### Experiment 2 — Session isolation

| Session | User name | Reported issue | Error code |
|---|---|---|---|
| session-a | | | |
| session-b | | | |

**Was information shared between sessions?**

### Experiment 3 — Token consumption

| Conversation turn | Stored messages | Input tokens | Output tokens |
|---|---|---|---|
| Turn 1 | | | |
| Turn 2 | | | |
| Turn 3 | | | |
| Turn 4 | | | |

**Observations:**

### Experiment 4 — Context trimming

| Parameter | Full history | Trimmed history |
|---|---|---|
| Stored messages | | |
| Messages supplied | | |
| Input tokens | | |
| Information retained | | |
| Response quality | | |

**What information was lost?**

### Experiment 5 — Conversation reset

**Selected session:**

**Messages before reset:**

**Messages after reset:**

**Was the other session affected?**

### Experiment 6 — Process restart

**History before restart:**

**History after restart:**

**Reason:**

## Scenario-based interview questions

### Scenario 1

A user has exchanged 500 messages with an assistant. Sending the entire history on every request has become expensive.

How would you handle this?

**Answer:**

### Scenario 2

A user receives information from another user's conversation.

What could have caused this, and how would you prevent it?

**Answer:**

### Scenario 3

Your application runs on four workers, each maintaining an in-memory conversation store.

What problems could occur?

**Answer:**

### Scenario 4

Two requests belonging to the same conversation arrive simultaneously.

How would you prevent inconsistent conversation history?

**Answer:**

### Scenario 5

An important incident detail was supplied 50 messages ago and is no longer available after trimming.

How would you retain important information without supplying the entire conversation?

**Answer:**

## Learning reflection

- Does conversation memory mean that the LLM is being trained continuously?
- What are the limitations of in-memory history?
- How would you manage conversation history for thousands of users?
- When would you use trimming, summarization or retrieval-based memory?
- What additional security controls would be required in production?