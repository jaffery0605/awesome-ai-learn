# Assignment 02 — Multiple Nodes and State Propagation

## Objective

Understand how multiple LangGraph nodes communicate through shared state and execute in a predefined sequence.

## Business scenario

A support ticket must pass through three processing stages:

1. Receive the ticket.
2. Process the ticket and recommend an action.
3. Generate a final ticket summary.

Each stage is implemented as a separate LangGraph node.

## Concepts to learn

- Multiple nodes
- Sequential edges
- Shared graph state
- Partial state updates
- State propagation
- Separation of responsibilities
- Optional state fields

## Setup

Install the shared dependencies if not already installed:

```bash
pip install -r ../requirements.txt
```

Complete either `workflow.py` or `workflow.ipynb`. You do not need to complete both.

## Task 1 — Extend the state

Create a TypedDict named `TicketState`.

| Field | Data type | Required in initial input? |
|---|---|---|
| ticket_id | str | Yes |
| description | str | Yes |
| status | str | No |
| resolution | str | No |
| summary | str | No |

Explore how `NotRequired` from the typing module can represent fields populated during graph execution.

## Task 2 — Receive ticket node

Create a function named `receive_ticket`.

The function should:

- Accept TicketState.
- Read the ticket identifier and description.
- Set the status to `received`.
- Return only the required state updates.

## Task 3 — Process ticket node

Create a function named `process_ticket`.

The function should:

- Read the current ticket state.
- Set the status to `processed`.
- Set the resolution to `Investigate the reported issue.`
- Return only the required state updates.

Use a predefined resolution for this assignment. Do not introduce an LLM or classification logic.

## Task 4 — Finalize ticket node

Create a function named `finalize_ticket`.

The function should:

- Read the ticket identifier, description and resolution from state.
- Generate a summary using string formatting.
- Set the status to `completed`.
- Return the updated status and summary.

The completed status indicates that workflow processing has finished. It does not indicate that the real incident has been resolved.

## Task 5 — Build the graph

Register all three nodes using StateGraph.

Connect them in the following order:

```mermaid
flowchart TD
    START --> receive_ticket
    receive_ticket --> process_ticket
    process_ticket --> finalize_ticket
    finalize_ticket --> END
```

Compile and return the graph.

## Task 6 — Execute the graph

Use the following input:

```python
{
    "ticket_id": "INC002",
    "description": "Unable to access the payment dashboard"
}
```

Print the final state.

## Expected output

```python
{
    "ticket_id": "INC002",
    "description": "Unable to access the payment dashboard",
    "status": "completed",
    "resolution": "Investigate the reported issue.",
    "summary": "Ticket INC002: Unable to access the payment dashboard. Recommended action: Investigate the reported issue."
}
```

## Task 7 — Experiment

### Experiment 1 — Observe state propagation

Add a print statement at the beginning of each node to display its input state.

Observe how the state changes between nodes.

### Experiment 2 — Partial state updates

Ensure that each node returns only the fields it updates.

Observe whether the remaining fields are preserved.

### Experiment 3 — Change execution order

Temporarily modify the graph so that finalize_ticket executes before process_ticket.

Observe what happens when the resolution field has not yet been populated.

Explain the behaviour and restore the correct execution order.

### Experiment 4 — Overwrite a state field

Observe how the status field changes from received to processed to completed.

Explain why the final state contains only the latest status rather than all three values.

Record your observations in INTERVIEW.md.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate successful execution of all three nodes.
- Complete the experiments.
- Answer the questions in INTERVIEW.md.
- Keep the unused implementation template unchanged.
- Restore the correct workflow after experimentation.

## Useful documentation

- https://docs.langchain.com/oss/python/langgraph/graph-api
- https://docs.python.org/3/library/typing.html

## Out of scope

- Conditional routing
- Cyclic workflows
- State reducers
- LLM integration
- Tool calling
- Evaluation metrics

These concepts will be introduced in subsequent assignments.