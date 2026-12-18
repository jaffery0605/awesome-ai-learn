# Assignment 03 — Conditional Routing

## Objective

Understand how LangGraph selects different execution paths based on shared graph state.

## Business scenario

A support team receives different types of incidents.

Instead of processing every incident in the same way, the application should classify the ticket and route it to the appropriate handler.

## Concepts to learn

- Conditional edges
- Routing functions
- Rule-based classification
- Branching workflows
- Multiple execution paths
- Converging workflow branches

## Setup

Install the shared dependencies if not already installed:

```bash
pip install -r ../requirements.txt
```

Complete either workflow.py or workflow.ipynb. You do not need to complete both.

## Task 1 — Define the state

Create a TypedDict named TicketState.

| Field | Data type | Required initially? |
|---|---|---|
| ticket_id | str | Yes |
| description | str | Yes |
| status | str | No |
| category | str | No |
| assigned_team | str | No |
| resolution | str | No |
| summary | str | No |

Use NotRequired for fields populated during execution.

## Task 2 — Receive ticket

Implement receive_ticket.

Set the ticket status to received.

## Task 3 — Classify ticket

Implement classify_ticket using simple Python conditions.

Convert the description to lowercase before checking keywords.

| Category | Keywords |
|---|---|
| access | login, password, access, locked |
| payment | payment, refund, transaction |
| general | No matching keywords |

Check the access category first, followed by payment.

If no keywords match, assign the general category.

Return the classified category as a state update.

Do not use an LLM.

## Task 4 — Create the routing function

Implement route_ticket.

Read the category from the current graph state and return one of the following routing labels:

- access
- payment
- general

The routing function should determine the next execution path rather than update graph state.

## Task 5 — Implement category handlers

Create three separate handler functions.

### access_handler

Return:

- assigned_team: Access Management
- resolution: Verify account credentials and access permissions.
- status: processed

### payment_handler

Return:

- assigned_team: Payment Operations
- resolution: Verify the payment transaction status.
- status: processed

### general_handler

Return:

- assigned_team: General Support
- resolution: Review the reported issue manually.
- status: processed

These are predefined recommendations for learning purposes.

## Task 6 — Finalize ticket

Implement finalize_ticket.

Read the ticket identifier, category, assigned team and resolution.

Generate a summary using string formatting and update the status to completed.

Completed means workflow processing has finished, not that the real incident has been resolved.

## Task 7 — Build the graph

Register the required nodes using StateGraph.

Connect START to receive_ticket and receive_ticket to classify_ticket.

Use add_conditional_edges to connect classify_ticket to the appropriate handler through route_ticket.

Provide a mapping between routing labels and handler node names.

Connect all three handlers to finalize_ticket.

Connect finalize_ticket to END.

Compile and return the graph.

The routing function does not need to be registered as a separate graph node.

## Task 8 — Execute the workflow

Execute the graph using the following sample incidents:

```python
tickets = [
    {
        "ticket_id": "INC003",
        "description": "Unable to login to my account"
    },
    {
        "ticket_id": "INC004",
        "description": "My payment transaction failed"
    },
    {
        "ticket_id": "INC005",
        "description": "The application is responding slowly"
    },
    {
        "ticket_id": "INC006",
        "description": "Unable to access the payment dashboard"
    }
]
```

Print the final state for each incident.

## Expected behaviour

| Incident | Category | Assigned team |
|---|---|---|
| INC003 | access | Access Management |
| INC004 | payment | Payment Operations |
| INC005 | general | General Support |
| INC006 | access | Access Management |

Example final state:

```python
{
    "ticket_id": "INC003",
    "description": "Unable to login to my account",
    "status": "completed",
    "category": "access",
    "assigned_team": "Access Management",
    "resolution": "Verify account credentials and access permissions.",
    "summary": "Ticket INC003 | Category: access | Team: Access Management | Resolution: Verify account credentials and access permissions."
}
```

## Task 9 — Experiment

### Experiment 1 — Observe execution paths

Add print statements inside each handler.

Execute all four sample incidents and observe which handler executes.

Verify that only one handler executes per incident.

### Experiment 2 — Change keyword precedence

Temporarily check payment keywords before access keywords.

Execute INC006 again.

Observe how the classification and routing decisions change.

Restore the original keyword precedence.

### Experiment 3 — Unknown routing destination

Temporarily return an unsupported routing label from route_ticket.

Observe the resulting behaviour or exception.

Restore the correct routing function.

### Experiment 4 — Classification limitations

Try the following descriptions:

- I cannot sign in to my account.
- My account is not locked, but my refund is delayed.

Observe whether keyword-based classification produces appropriate results.

Explain why simple keyword matching cannot always understand user intent.

Do not introduce an LLM to solve these limitations yet.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate all three execution paths.
- Complete the experiments.
- Answer the questions in INTERVIEW.md.
- Restore the correct workflow after experimentation.
- Keep the unused implementation template unchanged.

## Useful documentation

- https://docs.langchain.com/oss/python/langgraph/graph-api

## Out of scope

- LLM-based classification
- Tool calling
- Cyclic workflows
- State reducers
- Parallel execution
- Evaluation metrics