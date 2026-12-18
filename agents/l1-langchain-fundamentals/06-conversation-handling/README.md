# Assignment 06 — Conversation Handling and Context Management

## Objective

Understand how to implement multi-turn conversations, maintain message history, isolate sessions and manage context growth using LangChain.

## Business scenario

Develop a conversational IT support assistant that remembers previously supplied incident details within a conversation.

Different support engineers must have independent conversation histories.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Reuse the model configuration from Assignment 01.

Complete either workflow.py or workflow.ipynb.

## Task 1 — Demonstrate stateless invocation

Implement demonstrate_stateless.

Send the following messages as two independent model invocations:

1. "My name is Alex, and I cannot access the payment dashboard."
2. "What is my name and which application am I having trouble with?"

Do not supply the first response or message history during the second invocation.

Observe whether the model can reliably answer the second question.

Understand that ordinary independent model invocations do not automatically retain previous conversation messages.

## Task 2 — Implement manual message history

Implement chat_with_manual_history.

Maintain a list containing HumanMessage and AIMessage objects.

For every user turn:

1. Create a HumanMessage.
2. Combine the system instructions, previous history and current message.
3. Invoke the model.
4. Append the current human message and successful AI response to history.
5. Return the response.

Do not append the same message twice.

Do not store failed model responses as successful assistant messages.

## Task 3 — Create a reusable conversation prompt

Implement build_chat_chain.

Use ChatPromptTemplate.from_messages() with:

- System instructions
- MessagesPlaceholder named history
- Human message containing the input variable

The system instructions should require the assistant to:

- Act as an IT support assistant.
- Use previously supplied incident details.
- Ask for missing information.
- Avoid inventing facts.
- Avoid claiming that external actions have been performed.

Combine the prompt and model using LCEL.

Return the AIMessage rather than converting it to a string.

## Task 4 — Manage independent sessions

Implement get_session_history.

Maintain a dictionary mapping session identifiers to InMemoryChatMessageHistory objects.

Create a new history object when a session identifier is encountered for the first time.

Return the existing history for subsequent requests belonging to the same session.

Use synthetic session identifiers only.

## Task 5 — Automate message history

Implement build_history_chain.

Wrap the conversation chain using RunnableWithMessageHistory.

Configure:

- get_session_history as the history factory
- input_messages_key as input
- history_messages_key as history

Invoke the wrapped chain using a session identifier:

```python
config={
    "configurable": {
        "session_id": "session-a"
    }
}
```

Observe how user and assistant messages are added automatically.

Do not manually append messages when using this wrapper.

## Task 6 — Demonstrate multi-turn conversations

Use the following conversation for session-a:

1. "My name is Alex. I cannot access the payment dashboard."
2. "The application displays AUTH-403."
3. "Restarting the browser did not resolve the issue."
4. "Summarize everything I have reported so far."

Expected information:

- User name: Alex
- Application: Payment dashboard
- Error code: AUTH-403
- Browser restart was unsuccessful

Exact wording may vary.

## Task 7 — Demonstrate session isolation

Create another conversation using session-b:

1. "My name is Sam. My payment transaction timed out."
2. "The error code is PAY-202."
3. "What issue did I report?"

Verify that session-b does not receive Alex's conversation history.

Return to session-a and ask:

"What error code did I report?"

Inspect the stored messages for both sessions.

Understand that session identifiers alone are not authentication or authorization controls.

## Task 8 — Inspect conversation history

Implement inspect_history.

Print:

- Session identifier
- Number of stored messages
- Message types
- Message content

Where available, inspect the model's input token usage across conversation turns.

Observe how repeatedly supplying previous messages can increase token consumption.

## Task 9 — Implement context trimming

Implement trim_history.

Use trim_messages() from langchain_core.messages.

For the initial experiment, retain a maximum of four historical messages using len as the message counter.

Use the last strategy and ensure the retained history starts with a human message.

Keep system instructions separate from the stored conversation history.

Always preserve the latest user input.

Understand that four messages does not mean four tokens.

Optionally explore token-based trimming using the selected model's token-counting capability.

## Task 10 — Integrate trimming into the chain

Implement build_trimmed_chat_chain.

Use RunnablePassthrough.assign() or RunnableLambda to trim the history supplied to the prompt.

Apply trimming to the model input without deleting the original stored history.

Compare:

- Full stored history
- History supplied to the model
- Latest user message

The system instructions must remain available after trimming.

## Task 11 — Experiment with context loss

Create a conversation containing more than four historical messages.

Ask the assistant to recall information supplied at the beginning of the conversation.

Compare responses using:

- Complete conversation history
- Trimmed conversation history

Observe whether important information is lost.

Explain the trade-off between context size, token consumption and response quality.

## Task 12 — Reset a conversation

Implement clear_session.

Clear the stored history for a selected session.

Verify that clearing session-a does not affect session-b.

Ask session-a to recall previously supplied incident information.

Observe the result.

## Task 13 — Explore process restarts

Create a conversation and inspect its history.

Restart the Python process or Jupyter kernel.

Inspect the history again.

Explain why InMemoryChatMessageHistory does not provide durable persistence across process restarts.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate stateless and multi-turn invocation.
- Implement manual and automatic history management.
- Demonstrate independent sessions.
- Implement context trimming.
- Demonstrate conversation reset.
- Complete the experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials or real user conversation data.

## Useful documentation

- https://docs.langchain.com/oss/python/langchain/messages
- https://reference.langchain.com/python/langchain-core/runnables/
- https://reference.langchain.com/python/langchain-core/messages/

## Out of scope

- Database-backed conversation history
- LangGraph checkpointing
- Long-term memory
- Semantic memory retrieval
- Conversation summarization pipelines
- Distributed session management
- Tool calling
- Automated evaluation