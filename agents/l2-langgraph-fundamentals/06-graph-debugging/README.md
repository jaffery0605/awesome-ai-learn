# Assignment 06 — Graph Debugging and Visualization

## Objective

Understand how to inspect, visualize and debug LangGraph workflows using streaming, graph visualization, logging and exception handling.

## Business scenario

A support engineer reports that an application health-check workflow is escalating tickets unexpectedly.

The final workflow response does not provide sufficient information to understand the problem.

We need to inspect intermediate node execution, state updates and routing decisions to identify the cause.

## Prerequisites

Complete Assignment 05 before starting this assignment.

Reuse your health-check workflow, including its state reducers and conditional retry mechanism.

## Setup

Install the shared dependencies if not already installed:

```bash
pip install -r ../requirements.txt
```

Complete either workflow.py or workflow.ipynb.

## Task 1 — Reuse the existing workflow

Copy the following components from Assignment 05:

- TicketState
- receive_ticket
- check_service
- route_check
- mark_available
- escalate_ticket
- build_graph

You do not need to copy the separate custom reducer or MessagesState demonstrations.

Use the following incident throughout the assignment:

```python
{
    "ticket_id": "INC011",
    "description": "Intermittent application outage",
    "health_checks": [False, False, True],
    "max_attempts": 3,
    "check_history": [],
    "activity_log": []
}
```

## Task 2 — Execute using invoke

Implement execute_with_invoke.

Execute the compiled graph using invoke() and print the final state.

Observe whether invoke() directly returns intermediate node updates.

## Task 3 — Execute using stream updates

Implement execute_with_updates.

Execute the graph using stream() with stream_mode="updates".

Iterate through the returned events and print:

- Node name
- State fields updated by the node
- Values returned by the node

Example event:

```python
{
    "check_service": {
        "attempts": 1,
        "service_available": False,
        "check_history": [False],
        "activity_log": ["Attempt 1: Unavailable"]
    }
}
```

Observe how the same node appears multiple times during cyclic execution.

## Task 4 — Execute using stream values

Implement execute_with_values.

Execute the graph using stream() with stream_mode="values".

Print each state snapshot.

Observe the difference between individual node updates and complete state snapshots.

Pay particular attention to the check_history and activity_log fields.

## Task 5 — Compare execution modes

Execute the same incident independently using:

- invoke()
- stream() with updates
- stream() with values

Use fresh initial state for each execution.

Explain the differences in INTERVIEW.md.

## Task 6 — Visualize the graph

Implement visualize_graph.

Generate the Mermaid representation of the compiled graph using get_graph() and draw_mermaid().

Print the Mermaid definition and save it to graph.mmd.

Identify:

- Entry node
- Processing nodes
- Conditional edges
- Retry loop
- Exit paths

Optionally generate a PNG using draw_mermaid_png().

PNG generation may require network access or an additional rendering backend. If unavailable, the Mermaid definition is sufficient.

## Task 7 — Introduce logging

Use Python's built-in logging module.

Add meaningful log messages inside the processing nodes and routing function.

Include:

- Ticket identifier
- Current node name
- Attempt number where applicable
- Health-check result
- Routing decision
- Final status

Use INFO for normal execution, WARNING for unavailable services or escalation, and ERROR for execution failures.

Do not log credentials or sensitive information.

## Task 8 — Simulate a node failure

Temporarily modify check_service to raise a RuntimeError during the second attempt.

Execute the workflow using stream_mode="updates".

Observe:

- Which nodes completed before the failure?
- Which node raised the exception?
- Were any subsequent nodes executed?
- Was a final state returned successfully?

Handle the exception at the graph invocation or stream iteration boundary.

Log the exception using logger.exception().

Do not report the workflow as successfully completed when an exception occurs.

Restore the original node implementation after the experiment.

## Task 9 — Debug an incorrect routing decision

Temporarily change route_check so that the maximum attempt condition is checked before application availability.

Execute the sample incident using streaming.

Identify the incorrect routing decision on the final attempt.

Use the logs and intermediate state to explain why the ticket was escalated despite the successful health check.

Restore the correct routing logic.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate invoke and both streaming modes.
- Generate the Mermaid graph definition.
- Add meaningful execution logs.
- Demonstrate and explain the simulated failure.
- Complete INTERVIEW.md.
- Restore the working implementation after experimentation.

## Useful documentation

- https://docs.langchain.com/oss/python/langgraph/streaming
- https://docs.langchain.com/oss/python/langgraph/graph-api
- https://docs.python.org/3/library/logging.html

## Out of scope

- LangSmith integration
- OpenTelemetry
- Production monitoring
- LLM token streaming
- Checkpointing
- Persistent execution history
- Automated evaluation

These topics will be introduced in later levels.