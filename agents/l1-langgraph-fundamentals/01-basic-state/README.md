# Assignment 01 — Basic State and First LangGraph Workflow

## Objective

Understand the fundamentals of LangGraph by implementing a simple support ticket processing workflow.

## Business scenario

A support ticket has been received by an application. We need to process the ticket and update its status.

For this assignment, processing simply means changing the ticket status from `received` to `processed`.

## Concepts to learn

- State
- TypedDict
- StateGraph
- Nodes
- Edges
- START and END
- Graph compilation
- Graph invocation

## Setup

Install the dependencies from the parent directory:

```bash
pip install -r ../requirements.txt
```

You may complete either `workflow.py` or `workflow.ipynb`.

You do not need to complete both.

## Task 1 — Define the state

Create a TypedDict named `TicketState` containing:

| Field | Data type |
|---|---|
| ticket_id | str |
| description | str |
| status | str |

This state represents the information shared throughout the graph.

## Task 2 — Create a node

Create a function named `process_ticket`.

The function should:

- Accept TicketState as input.
- Read the current ticket information.
- Update the status to `processed`.
- Return the required state update.

## Task 3 — Build the graph

Using LangGraph:

1. Initialize StateGraph using TicketState.
2. Register the process_ticket node.
3. Connect START to process_ticket.
4. Connect process_ticket to END.
5. Compile the graph.

## Task 4 — Execute the graph

Invoke the compiled graph using the following input:

```python
{
    "ticket_id": "INC001",
    "description": "Unable to access the application",
    "status": "received"
}
```

Print the final state.

## Expected output

```python
{
    "ticket_id": "INC001",
    "description": "Unable to access the application",
    "status": "processed"
}
```

## Task 5 — Experiment

After completing the workflow:

1. Change the ticket identifier and description. Observe the output.
2. Return only the updated status from the node. Observe what happens to the other state fields.
3. Add a print statement inside the node and observe when it executes.

Explain your observations in INTERVIEW.md.

## Useful documentation

- https://docs.langchain.com/oss/python/langgraph/overview
- https://docs.langchain.com/oss/python/langgraph/graph-api

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate successful graph execution.
- Answer the questions in INTERVIEW.md.
- Keep the unused implementation template unchanged.
- Follow the repository contribution guidelines.

## Out of scope

Do not introduce LLMs, conditional routing, tool calling, databases or evaluation metrics in this assignment.