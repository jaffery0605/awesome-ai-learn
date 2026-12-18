# Assignment 05 — State Reducers

## Objective

Understand how LangGraph combines state updates using reducers and how information can be accumulated across multiple node executions.

## Business scenario

An application health-check workflow currently retains only the latest health result.

Support engineers require a history of every health check and a record of the actions performed during workflow execution.

Extend the cyclic workflow from Assignment 04 to support these requirements.

## Concepts to learn

- Default state update behaviour
- Reducers
- Annotated
- operator.add
- Accumulating list values
- Custom reducers
- Introduction to MessagesState

## Setup

Install the shared dependencies if not already installed:

```bash
pip install -r ../requirements.txt
```

Complete either workflow.py or workflow.ipynb.

## Task 1 — Extend the state

Create a TypedDict named TicketState.

| Field | Data type | Update behaviour |
|---|---|---|
| ticket_id | str | Overwrite |
| description | str | Overwrite |
| health_checks | list[bool] | Overwrite |
| max_attempts | int | Overwrite |
| attempts | int | Overwrite |
| service_available | bool | Overwrite |
| status | str | Overwrite |
| resolution | str | Overwrite |
| check_history | list[bool] | Accumulate |
| activity_log | list[str] | Accumulate |

Use NotRequired for fields populated during execution.

Use Annotated and operator.add to configure reducers for check_history and activity_log.

Do not configure reducers for every field. Some fields should retain only their latest value.

## Task 2 — Receive ticket

Implement receive_ticket.

Initialize the attempt counter to zero and status to received.

Return an activity log entry:

```python
["Ticket received"]
```

## Task 3 — Check application health

Reuse the health-check logic from Assignment 04.

Additionally, return:

- The current health result as a single-element list in check_history.
- An activity log entry containing the attempt number and result.

Example partial update for the first failed attempt:

```python
{
    "attempts": 1,
    "service_available": False,
    "check_history": [False],
    "activity_log": ["Attempt 1: Unavailable"]
}
```

Return only the newly generated history entry. Do not manually append the previous history.

Allow the reducer to combine the existing and incoming values.

## Task 4 — Route the workflow

Reuse the routing logic from Assignment 04.

1. If the application is available, return available.
2. If the maximum attempts have been reached, return escalate.
3. Otherwise, return retry.

## Task 5 — Handle the final outcome

Implement mark_available and escalate_ticket.

Update the status and resolution.

Additionally, return the appropriate activity log entry:

- Application available
- Ticket escalated

## Task 6 — Build the graph

Reuse the cyclic graph architecture from Assignment 04.

The execution paths remain unchanged. Only the state definition and node updates are extended.

## Task 7 — Execute the workflow

Use the following sample incident:

```python
{
    "ticket_id": "INC010",
    "description": "Intermittent application outage",
    "health_checks": [False, False, True],
    "max_attempts": 3,
    "check_history": [],
    "activity_log": []
}
```

Print the final state.

## Expected output

```python
{
    "ticket_id": "INC010",
    "description": "Intermittent application outage",
    "health_checks": [False, False, True],
    "max_attempts": 3,
    "attempts": 3,
    "service_available": True,
    "status": "service_available",
    "resolution": "Application health check succeeded.",
    "check_history": [False, False, True],
    "activity_log": [
        "Ticket received",
        "Attempt 1: Unavailable",
        "Attempt 2: Unavailable",
        "Attempt 3: Available",
        "Application available"
    ]
}
```

## Task 8 — Experiment with reducers

### Experiment 1 — Remove the reducer

Temporarily remove Annotated and operator.add from check_history.

Execute the workflow again.

Observe what happens to previously recorded health results.

Restore the reducer.

### Experiment 2 — Return the entire history

Temporarily modify check_service to return the existing history combined with the latest result.

Keep the reducer enabled.

Observe whether previous entries are duplicated.

Explain why nodes should return only the new values when using an additive reducer.

Restore the original implementation.

### Experiment 3 — Apply a reducer to the attempt counter

Temporarily configure attempts with an additive reducer while keeping the existing increment logic unchanged.

Observe how the counter behaves.

Explain why returning the current total is different from returning an increment.

Restore the original counter definition.

## Task 9 — Create a custom reducer

Implement a function named merge_unique.

It should accept two lists of strings and return a combined list without duplicate entries, preserving their first occurrence order.

Example:

```python
existing = ["Application Support", "Payment Operations"]
incoming = ["Application Support", "Access Management"]
```

Expected result:

```python
[
    "Application Support",
    "Payment Operations",
    "Access Management"
]
```

Create a small separate graph to demonstrate this reducer using two sequential nodes that return overlapping team names.

Do not modify the main health-check workflow.

## Task 10 — Explore MessagesState

Import MessagesState from LangGraph.

Create a separate graph with two nodes.

The first node returns a HumanMessage containing:

"Unable to access the application"

The second node returns an AIMessage containing:

"Please verify your access permissions."

Invoke the graph with an empty messages list.

Observe how both messages are retained.

These messages are manually constructed. Do not call an LLM.

Explore how the add_messages reducer differs from ordinary list concatenation.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate accumulated health-check history.
- Complete the reducer experiments.
- Demonstrate a custom reducer.
- Demonstrate MessagesState.
- Answer the questions in INTERVIEW.md.
- Restore the correct implementation after experimentation.

## Useful documentation

- https://docs.langchain.com/oss/python/langgraph/graph-api
- https://docs.python.org/3/library/typing.html
- https://docs.python.org/3/library/operator.html

## Out of scope

- LLM integration
- Tool calling
- Parallel execution
- Persistent conversation memory
- Checkpointing
- Evaluation metrics