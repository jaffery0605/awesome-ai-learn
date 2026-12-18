# Assignment 04 — Cyclic Workflows

## Objective

Understand how LangGraph executes cyclic workflows, maintains state across repeated node executions and terminates loops based on conditions.

## Business scenario

A support ticket reports that an application is unavailable.

The workflow should check the application health and retry if necessary.

If the application becomes available, the workflow should finish successfully. If the maximum number of attempts is reached and the application remains unavailable, the ticket should be escalated.

## Concepts to learn

- Cyclic graphs
- Conditional loops
- Attempt counters
- Termination conditions
- State updates across iterations
- Graph recursion limits

## Setup

Install the shared dependencies if not already installed:

```bash
pip install -r ../requirements.txt
```

Complete either workflow.py or workflow.ipynb.

## Task 1 — Define the state

Create a TypedDict named TicketState.

| Field | Data type | Required initially? |
|---|---|---|
| ticket_id | str | Yes |
| description | str | Yes |
| health_checks | list[bool] | Yes |
| max_attempts | int | Yes |
| attempts | int | No |
| service_available | bool | No |
| status | str | No |
| resolution | str | No |

The health_checks list represents simulated application health responses.

True means the application is available.

False means the application is unavailable.

Assume max_attempts is positive and health_checks contains at least max_attempts values.

## Task 2 — Receive ticket

Implement receive_ticket.

Initialize:

- attempts: 0
- status: received

## Task 3 — Check application health

Implement check_service.

The function should:

1. Read the current attempt counter.
2. Read the corresponding health response from health_checks using the current counter as the list index.
3. Increment attempts by one.
4. Update service_available.
5. Return the required state updates.

Print the attempt number and health check result.

Do not modify the health_checks list.

## Task 4 — Create the routing function

Implement route_check.

Use the following decision order:

1. If the application is available, return available.
2. Otherwise, if attempts has reached max_attempts, return escalate.
3. Otherwise, return retry.

The routing function should not modify state.

## Task 5 — Handle successful checks

Implement mark_available.

Return:

- status: service_available
- resolution: Application health check succeeded.

## Task 6 — Handle unsuccessful checks

Implement escalate_ticket.

Return:

- status: escalated
- resolution: Application remains unavailable. Escalate to Application Support.

## Task 7 — Build the graph

Register all four processing nodes.

Connect START to receive_ticket.

Connect receive_ticket to check_service.

Use add_conditional_edges after check_service with the following mapping:

| Routing label | Destination |
|---|---|
| available | mark_available |
| retry | check_service |
| escalate | escalate_ticket |

Connect mark_available and escalate_ticket to END.

Compile and return the graph.

## Task 8 — Execute the workflow

Execute the following three sample incidents:

```python
tickets = [
    {
        "ticket_id": "INC007",
        "description": "Application unavailable",
        "health_checks": [True, False, False],
        "max_attempts": 3
    },
    {
        "ticket_id": "INC008",
        "description": "Intermittent application outage",
        "health_checks": [False, False, True],
        "max_attempts": 3
    },
    {
        "ticket_id": "INC009",
        "description": "Persistent application outage",
        "health_checks": [False, False, False],
        "max_attempts": 3
    }
]
```

Print the final state for each incident.

## Expected behaviour

| Ticket | Attempts | Service available | Final status |
|---|---|---|---|
| INC007 | 1 | True | service_available |
| INC008 | 3 | True | service_available |
| INC009 | 3 | False | escalated |

Notice that a successful health check on the final permitted attempt should not result in escalation.

## Task 9 — Experiment

### Experiment 1 — Observe repeated execution

Print the current attempt number inside check_service.

Observe how the same node executes multiple times while retaining the updated state.

### Experiment 2 — Change the maximum attempts

Change max_attempts to 2 for INC008.

Observe the final status and explain why it changed.

### Experiment 3 — Change routing precedence

Temporarily check the maximum attempt condition before checking application availability.

Execute INC008.

Observe why this can produce an incorrect escalation.

Restore the correct routing order.

### Experiment 4 — Explore recursion limits

Execute INC009 using:

```python
graph.invoke(ticket, config={"recursion_limit": 2})
```

Observe the GraphRecursionError.

Understand that LangGraph's recursion limit controls graph execution steps, not the number of business-level retry attempts.

Restore normal invocation after the experiment.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate all three sample scenarios.
- Complete the experiments.
- Answer the questions in INTERVIEW.md.
- Keep the unused implementation template unchanged.

## Useful documentation

- https://docs.langchain.com/oss/python/langgraph/graph-api
- https://docs.langchain.com/oss/python/langgraph/errors/GRAPH_RECURSION_LIMIT

## Out of scope

- LLM integration
- External API calls
- Actual application recovery
- Retry delays and exponential backoff
- State reducers
- Checkpointing
- Evaluation metrics