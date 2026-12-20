# Assignment 05 — Failure Handling and Fallbacks

## Objective

Implement resilient LLM-powered LangGraph workflows using bounded retries, timeouts, fallback models, exception classification and graceful degradation.

## Business scenario

The support workflow depends on external LLM providers.

Temporary provider failures should not immediately terminate incident processing. Permanent failures should not trigger unnecessary retries.

If recovery is unsuccessful, the workflow must return an escalation report rather than inventing a recommendation.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Complete either workflow.py or workflow.ipynb.

Use simulated failures before testing real model integrations.

## Task 1 — Define failure types

Create custom exceptions:

- TransientModelError
- PermanentModelError
- InvalidModelOutputError

Understand which failures are eligible for retries and fallbacks.

Do not classify every exception as a temporary provider failure.

## Task 2 — Extend graph state

Create a TypedDict named TicketState.

Required input fields:

- ticket_id: str
- description: str

Fields populated during execution:

- status: str
- category: str
- model_used: str or None
- fallback_used: bool
- primary_attempts: int
- fallback_attempts: int
- errors: list[dict]
- requires_review: bool
- report: str

Use NotRequired for fields populated during execution.

Store sanitized failure information.

Never store API credentials or authentication headers in the state.

## Task 3 — Configure model timeouts

Implement initialize_models.

Initialize a primary model and an optional fallback model.

Configure:

- Request timeout: 10 seconds.
- Provider SDK automatic retries: 0.
- Temperature: 0.

Disabling provider-level retries allows the assignment to demonstrate application-level retry behaviour without hidden nested retries.

The request timeout is not necessarily the maximum duration of the entire workflow.

If a fallback model is unavailable, continue using the simulated fallback.

## Task 4 — Implement a simulated model

Implement build_simulated_model.

The simulator should accept a predefined sequence of outcomes.

Supported outcomes:

- success
- timeout
- rate_limit
- service_unavailable
- authentication_error
- invalid_output

For each invocation, consume the next configured outcome.

Return a valid structured classification for success.

Raise the corresponding custom exception for failure.

Create a fresh simulator for each experiment so that previous invocations do not affect subsequent experiments.

## Task 5 — Understand LangGraph RetryPolicy

Create a small demonstration graph containing a simulated unreliable node.

Configure RetryPolicy with:

- max_attempts = 3
- initial_interval = 0.5
- backoff_factor = 2
- max_interval = 4
- jitter = True

Configure retry_on so that only transient model failures are retried.

Demonstrate:

- Failure followed by success.
- Repeated transient failure.
- Permanent failure.

Understand that max_attempts includes the initial attempt.

Observe what happens when the retry limit is exhausted.

Do not assume LangGraph automatically routes to a fallback node after retry exhaustion.

## Task 6 — Implement bounded retries

Implement invoke_with_retry.

For the main workflow, use explicit retry handling so that exhausted attempts can be converted into graph state and routed to a fallback node.

Requirements:

- Maximum three primary attempts.
- Maximum two fallback attempts.
- Retry transient failures only.
- Stop immediately for permanent failures.
- Apply exponential backoff with jitter.
- Cap the retry delay.
- Respect a provider-supplied retry delay when available and within the remaining execution budget.
- Do not sleep after the final failed attempt.
- Record attempt counts and sanitized failure details.
- Return a structured invocation outcome.

Do not combine this retry loop with LangGraph RetryPolicy on the same node.

Unexpected programming errors should propagate instead of being silently treated as model outages.

## Task 7 — Implement receive_ticket

Validate the incident identifier and description.

Initialize attempt counters, error records and fallback status.

Reject invalid input before invoking any model.

## Task 8 — Implement primary_classification

Invoke the primary classification chain using invoke_with_retry.

On success:

- Store the predicted category.
- Set model_used to primary.
- Set status to classified.

On exhausted transient failures:

- Set status to fallback_required.

On permanent or unsupported failures:

- Set status to review_required.

Preserve attempt counts and failure records.

## Task 9 — Implement primary routing

Implement route_after_primary.

Supported routes:

- success
- fallback
- escalate

Select the route using the recorded invocation outcome.

Do not invoke another LLM to make this routing decision.

## Task 10 — Implement fallback_classification

Invoke the fallback model using its own bounded retry policy.

Use the same structured output schema as the primary model.

On success:

- Store the predicted category.
- Set model_used to fallback.
- Set fallback_used to True.
- Set status to classified.

On failure:

- Set status to review_required.
- Set requires_review to True.

Do not route back to the primary model.

## Task 11 — Implement final validation

Implement validate_classification.

Check that the returned category belongs to the supported categories.

Route unknown classifications to manual review.

Do not accept an invalid or missing classification simply because the fallback model responded successfully.

This assignment focuses on resilient classification. Reuse the same recovery pattern for specialized processing and semantic validation in the final capstone.

## Task 12 — Implement escalation

Implement escalate_ticket.

Set status to review_required.

Preserve:

- Original incident.
- Failure information.
- Attempt counts.
- Whether fallback was attempted.

Generate a useful explanation for manual review.

Do not invent a classification or claim that the incident was resolved.

## Task 13 — Implement finalize_ticket

Generate a report containing:

- Ticket identifier.
- Processing status.
- Classification, if available.
- Model used.
- Primary attempts.
- Fallback attempts.
- Sanitized failure reasons.
- Manual review requirement.

## Task 14 — Build the graph

Connect START to receive_ticket.

Connect receive_ticket to primary_classification.

Use conditional edges to route to:

- validate_classification
- fallback_classification
- escalate_ticket

Connect successful fallback execution to validate_classification.

Connect failed fallback execution to escalate_ticket.

Connect classification validation to finalize_ticket or escalate_ticket as appropriate.

Connect escalate_ticket to finalize_ticket.

Connect finalize_ticket to END.

Ensure that no execution path creates an unlimited retry cycle.

## Task 15 — Complete controlled experiments

### Experiment 1 — Primary success

Primary outcomes: success

Expected primary attempts: 1

Expected fallback attempts: 0

### Experiment 2 — Temporary timeout

Primary outcomes: timeout, success

Expected primary attempts: 2

Expected fallback attempts: 0

### Experiment 3 — Primary recovery exhausted

Primary outcomes: timeout, rate_limit, service_unavailable

Fallback outcomes: success

Expected primary attempts: 3

Expected fallback attempts: 1

### Experiment 4 — Both models unavailable

Primary outcomes: timeout, timeout, timeout

Fallback outcomes: service_unavailable, service_unavailable

Expected primary attempts: 3

Expected fallback attempts: 2

Expected outcome: manual review.

### Experiment 5 — Authentication failure

Primary outcomes: authentication_error

Expected primary attempts: 1

Expected fallback attempts: 0

Expected outcome: manual review.

### Experiment 6 — Invalid structured output

Primary outcomes: invalid_output

Expected outcome: manual review under the baseline policy.

Explain how a bounded corrective retry could be introduced separately.

### Experiment 7 — Retry delay

Compare immediate retries with exponential backoff and jitter.

Record elapsed time and explain why immediate retries may worsen provider overload.

### Experiment 8 — RetryPolicy comparison

Compare LangGraph RetryPolicy with explicit retry handling.

Explain how exhausted exceptions and fallback routing differ.

### Experiment 9 — Logging

Log ticket identifier, node name, model role, attempt number, failure category and elapsed time.

Verify that credentials and sensitive incident content are not logged.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Implement simulated model failures.
- Demonstrate LangGraph RetryPolicy.
- Implement bounded retries in the main workflow.
- Implement fallback routing.
- Demonstrate permanent and transient failures.
- Implement graceful degradation.
- Complete the controlled experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials.

## Out of scope

- Persistent checkpointing
- Distributed circuit breakers
- Message queues
- Durable incident recovery
- External tool retries
- Human-in-the-loop interrupts
- Automated evaluation frameworks