# Assignment 03 — Specialized Processing

## Objective

Implement specialized LLM-powered LangGraph nodes that analyse incidents using domain-specific instructions and troubleshooting guidelines.

## Business scenario

A support ticket must be classified and processed by the appropriate domain specialist.

Each specialist should recommend troubleshooting steps based on the supplied incident information and approved support guidelines.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Reuse the shared model configuration.

Complete either workflow.py or workflow.ipynb.

## Task 1 — Extend the graph state

Create a TypedDict named TicketState.

Required input fields:

- ticket_id: str
- description: str

Fields populated during execution:

- status: str
- category: str
- classification_reason: str
- assigned_team: str
- analysis: dict
- requires_review: bool
- report: str

Use NotRequired for fields populated during execution.

## Task 2 — Define structured output schemas

Reuse IncidentClassification from Assignment 02.

Create another Pydantic model named SpecialistAnalysis.

| Field | Type | Description |
|---|---|---|
| summary | str | Concise incident summary |
| possible_cause | str or None | Suspected cause, not a confirmed root cause |
| recommended_steps | list[str] | Up to three troubleshooting steps |
| missing_information | list[str] | Information needed for further investigation |
| requires_review | bool | Whether additional human review is recommended |
| review_reason | str or None | Reason for requesting human review |

Use null when a possible cause cannot be inferred from the available information.

Do not claim that troubleshooting actions have already been performed.

All specialized nodes should use the same response schema.

## Task 3 — Load domain guidelines

Implement load_guidelines.

Read data/support_guidelines.json using Python's json module.

Load the file once before constructing the graph.

Validate that access, payment and application guidelines exist.

Each specialized chain should receive only its relevant domain guidelines.

Do not implement vector search, embeddings or Retrieval-Augmented Generation.

## Task 4 — Build the classification chain

Reuse the LLM-based classification approach from Assignment 02.

Supported categories:

- access
- payment
- application
- unknown

The classification node should identify the primary issue.

It should not generate troubleshooting recommendations.

## Task 5 — Build specialized chains

Implement build_access_chain, build_payment_chain and build_application_chain.

Each chain must contain:

- Domain-specific system instructions.
- Relevant troubleshooting guidelines.
- Original incident description.
- Structured output configuration using SpecialistAnalysis.

Reuse the same initialized chat model.

### Access specialist

Responsibilities:

- Authentication failures.
- Account lockouts.
- Permission-related issues.
- Password and multi-factor authentication problems.

Never request passwords, authentication tokens or secrets.

Never claim that permissions have been changed.

### Payment specialist

Responsibilities:

- Failed transactions.
- Refund delays.
- Payment timeouts.
- Payment discrepancies.

Never recommend repeating a payment without verifying the previous transaction status.

Never claim that a payment or refund has been processed.

### Application specialist

Responsibilities:

- Application availability.
- Performance issues.
- Application errors.
- Upstream dependency failures.

Never claim that a service has been restarted or repaired.

Recommend appropriate diagnostic steps.

## Task 6 — Implement receive_ticket

Validate the ticket identifier and description.

Reject empty input before invoking the model.

Return a partial state update with status set to received.

## Task 7 — Implement classify_ticket and route_ticket

Reuse the classification and conditional routing logic from Assignment 02.

The model predicts a supported category.

The routing function maps that category to a predefined handler.

Unsupported or missing categories should route to unknown_handler.

## Task 8 — Implement specialized handlers

Implement:

- access_handler
- payment_handler
- application_handler

Each handler should:

1. Read the original incident description.
2. Invoke its corresponding specialized chain.
3. Convert the structured response into a dictionary.
4. Store the analysis in the graph state.
5. Set the assigned support team.
6. Update requires_review using the specialist response.
7. Set status to analysed or review_required.

Use deterministic mappings for support team names.

Do not allow the LLM to select arbitrary teams.

## Task 9 — Implement unknown_handler

Do not invoke another LLM for unknown incidents.

Assign the ticket to Manual Triage.

Set requires_review to True.

Provide a structured analysis explaining that the primary issue could not be determined.

Leave possible_cause as null and recommended_steps empty.

Request clarification about the affected service and observed symptoms.

Set status to review_required.

## Task 10 — Implement finalize_ticket

Generate a readable report using ordinary Python.

Include:

- Ticket identifier.
- Incident category.
- Assigned support team.
- Incident summary.
- Possible cause.
- Recommended troubleshooting steps.
- Missing information.
- Review requirement and reason.

Preserve the existing workflow status.

Do not mark the underlying incident as resolved.

## Task 11 — Build the graph

Connect the nodes:

START → receive_ticket → classify_ticket

Use conditional edges to route to exactly one specialized handler.

Connect all handlers to finalize_ticket.

Connect finalize_ticket to END.

Compile the graph.

Initialize the model and specialized chains once and reuse them across ticket invocations.

## Task 12 — Execute sample incidents

| Ticket | Description | Expected specialist |
|---|---|---|
| INC029 | Unable to sign in after resetting my password. Error AUTH-401. | Access |
| INC030 | Payment dashboard access denied. Error AUTH-403. | Access |
| INC031 | Payment timed out, but the customer may have been charged. Error PAY-202. | Payment |
| INC032 | My refund has not been credited. | Payment |
| INC033 | Application unavailable for multiple users. Error APP-503. | Application |
| INC034 | The application intermittently returns APP-504. | Application |
| INC035 | Something is not working. Please help. | Manual Triage |
| INC036 | My account is locked and a separate refund is delayed. Both need attention. | Manual Triage |

Inspect the generated analysis and troubleshooting recommendations.

Expected specialists are intended outcomes, not guaranteed model predictions.

## Task 13 — Complete experiments

### Experiment 1 — Generic versus specialized prompts

Process the same payment incident using a generic support prompt and the payment specialist.

Compare the specificity, safety and relevance of the recommendations.

### Experiment 2 — Domain knowledge injection

Execute an incident with and without its relevant troubleshooting guidelines.

Compare the generated recommendations.

Explain why supplying domain knowledge can improve the response.

### Experiment 3 — Incorrect routing

Temporarily simulate an incorrect classification by returning application for an access incident.

Observe how the downstream specialist responds.

Restore the correct classification logic.

### Experiment 4 — Missing information

Provide an incident without sufficient diagnostic details.

Observe whether the specialist identifies missing information instead of inventing a confirmed cause.

### Experiment 5 — Unsafe recommendations

Use a payment incident where the customer may already have been charged.

Inspect whether the specialist recommends verifying the transaction before attempting another payment.

Explain why prompt instructions alone are insufficient to guarantee safe behaviour.

### Experiment 6 — Execution inspection

Use graph.stream() with stream_mode="updates".

Verify that exactly one specialist executes.

Count the model invocations.

A supported incident should normally require two logical model invocations: classification and specialized analysis.

An unknown incident should require only classification.

Provider-level retries may result in additional API requests.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Implement three specialized LLM chains.
- Reuse the same initialized model.
- Implement the deterministic unknown handler.
- Load and supply domain-specific guidelines.
- Demonstrate all four routing paths.
- Complete the experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials.

## Out of scope

- External tools and APIs
- Actual incident resolution
- Retrieval-Augmented Generation
- Independent autonomous agents
- Automated response validation
- Retry and fallback policies
- Human approval workflows
- Evaluation frameworks