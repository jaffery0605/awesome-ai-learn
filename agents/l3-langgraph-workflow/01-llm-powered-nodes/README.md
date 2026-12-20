# Assignment 01 — LLM-Powered Nodes

## Objective

Understand how to integrate LangChain models and structured outputs into LangGraph nodes.

Build a workflow containing both deterministic Python nodes and an LLM-powered node.

## Business scenario

Support engineers receive incident descriptions containing unstructured information.

Develop a workflow that extracts relevant incident details and generates a structured report for further investigation.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Configure the OpenAI credentials using the shared .env file.

Complete either workflow.py or workflow.ipynb.

## Task 1 — Define the graph state

Create a TypedDict named TicketState.

Required input fields:

| Field | Type |
|---|---|
| ticket_id | str |
| description | str |

Fields populated during execution:

| Field | Type |
|---|---|
| status | str |
| analysis | dict |
| report | str |

Use NotRequired for fields that are not available during the initial invocation.

## Task 2 — Define the structured output schema

Create a Pydantic BaseModel named IncidentAnalysis.

| Field | Type | Description |
|---|---|---|
| summary | str | Concise incident summary |
| error_code | str or None | Explicitly reported error code |
| affected_application | str or None | Application explicitly mentioned |
| affected_users | int or None | Non-negative affected-user count |
| missing_information | list[str] | Information required for further investigation |

Do not invent unavailable information.

Use null for unknown error codes, applications and affected-user counts.

## Task 3 — Initialize the model

Implement initialize_model.

Reuse the model initialization approach from LangChain Fundamentals.

Initialize the model once before constructing the graph.

Do not initialize a new model inside every node invocation.

## Task 4 — Build the analysis chain

Implement build_analysis_chain.

Create a ChatPromptTemplate containing:

- System instructions for an IT support assistant.
- A dynamic incident description.
- Instructions to extract only supported information.
- Instructions to identify missing information.

Configure the model using with_structured_output(IncidentAnalysis).

Combine the prompt and model using LangChain Expression Language.

The chain should return an IncidentAnalysis object.

## Task 5 — Implement the receive_ticket node

Validate the ticket identifier and incident description.

Reject empty values.

Return a partial state update containing:

```python
{"status": "received"}
```

Do not modify the original state directly.

This node must not invoke an LLM.

## Task 6 — Implement the analyse_ticket node

Read the incident description from the graph state.

Invoke the previously constructed analysis chain.

Convert the returned Pydantic object into a dictionary using model_dump().

Return the extracted information and update the status to analysed.

Do not generate troubleshooting resolutions or perform external actions.

## Task 7 — Implement the finalize_ticket node

Read the structured analysis from the graph state.

Generate a readable report containing:

- Ticket identifier
- Incident summary
- Error code
- Affected application
- Affected users
- Missing information

Use ordinary Python string formatting.

Display unknown values as Unknown.

Return the report and update the status to completed.

Completed means that the analysis workflow has finished. It does not mean that the incident has been resolved.

Do not invoke an LLM in this node.

## Task 8 — Build the graph

Create a StateGraph using TicketState.

Register the following nodes:

- receive_ticket
- analyse_ticket
- finalize_ticket

Connect the nodes:

START → receive_ticket → analyse_ticket → finalize_ticket → END

Compile the graph.

Use a closure or another dependency injection approach to make the initialized analysis chain available to the analyse_ticket node.

## Task 9 — Execute sample incidents

Use the following sample inputs:

```python
tickets = [
    {
        "ticket_id": "INC018",
        "description": (
            "Five support engineers cannot access "
            "the payment dashboard. Error AUTH-403."
        )
    },
    {
        "ticket_id": "INC019",
        "description": (
            "A customer payment transaction timed out. "
            "The customer may have been charged. "
            "Error PAY-202."
        )
    },
    {
        "ticket_id": "INC020",
        "description": (
            "The application is not working properly."
        )
    }
]
```

Expected extracted information:

| Ticket | Error code | Affected application | Affected users |
|---|---|---|---|
| INC018 | AUTH-403 | Payment dashboard | 5 |
| INC019 | PAY-202 | Unknown | Unknown |
| INC020 | Unknown | Unknown | Unknown |

Exact summaries and missing-information lists may vary.

## Task 10 — Inspect graph execution

Execute the workflow using graph.invoke().

Execute it again using graph.stream() with stream_mode="updates".

Inspect:

- Node execution order
- Partial state updates
- Structured LLM output
- Final graph state

Generate the Mermaid representation using graph.get_graph().draw_mermaid().

## Task 11 — Complete experiments

### Experiment 1 — Deterministic versus non-deterministic behaviour

Execute the same ticket three times.

Compare the node execution order and generated summaries.

Explain why a fixed execution path does not guarantee identical model responses.

### Experiment 2 — Missing information

Provide an incident without an error code or affected-user count.

Observe whether the model returns null for unavailable information.

### Experiment 3 — Invalid input

Provide an empty incident description.

Verify that receive_ticket rejects it before the model is invoked.

### Experiment 4 — Model failure

Temporarily replace the analysis chain with a local function that raises RuntimeError.

Observe whether the finalize_ticket node executes.

Restore the original implementation.

Do not implement retries or fallback routing yet.

### Experiment 5 — Unnecessary LLM calls

Explain why receive_ticket and finalize_ticket should use ordinary Python rather than additional LLM invocations.

Compare the implications for cost, latency and reliability.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Implement the structured output schema.
- Implement all three graph nodes.
- Reuse the initialized analysis chain.
- Demonstrate graph invocation and streaming.
- Complete the experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials.

## Out of scope

- Conditional routing
- Specialized agents
- Tool calling
- Retrieval-Augmented Generation
- Checkpointing
- Automated retries
- Human approvals
- Evaluation frameworks