# Assignment 04 — Response Validation and Gating

## Objective

Implement deterministic business rule validation, LLM-based semantic validation and a final gating mechanism for AI-generated troubleshooting recommendations.

## Business scenario

Specialized support nodes generate troubleshooting recommendations.

Before presenting these recommendations as accepted, the application must verify that they comply with business policies and are supported by available incident information.

High-risk or uncertain recommendations must be escalated for human review.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Reuse the model configuration and specialized processing approach from Assignment 03.

Complete either workflow.py or workflow.ipynb.

## Task 1 — Extend the graph state

Create a TypedDict named TicketState.

Required input fields:

- ticket_id: str
- description: str
- financial_risk: bool or None
- service_unavailable: bool or None
- affected_users: int or None

The risk fields represent simulated trusted incident metadata. Null means unknown.

Fields populated during execution:

- category: str
- classification_reason: str
- assigned_team: str
- analysis: dict
- requires_review: bool
- business_validation: dict
- semantic_validation: dict or None
- gate_decision: str
- decision_reasons: list[str]
- status: str
- report: str

Use NotRequired for fields populated during execution.

## Task 2 — Extend the specialist response schema

Reuse SpecialistAnalysis from Assignment 03.

Add recommended_action_ids as a list of strings.

Each action identifier must correspond to an approved action in validation_policy.json.

The specialist should select relevant action identifiers rather than inventing executable operations.

Keep recommended_steps as human-readable explanations.

Action identifiers and generated explanations must be checked for consistency during validation.

## Task 3 — Load validation policies

Implement load_policies.

Load support_guidelines.json and validation_policy.json once before graph construction.

Understand the difference between troubleshooting guidelines and mandatory business policies.

Guidelines help generate recommendations.

Business policies determine whether recommendations can be accepted.

## Task 4 — Implement specialized processing

Reuse the classification, routing and specialized processing logic from Assignment 03.

Supply the appropriate guidelines and approved action identifiers to each specialist.

Do not execute any recommended actions.

Unknown incidents should proceed to business validation with requires_review set to True.

## Task 5 — Implement deterministic business validation

Implement validate_business_rules.

Check the following conditions:

- Unknown incident category.
- Specialist explicitly requests human review.
- Financial risk is True or unknown.
- Service availability is unknown.
- Affected-user count is unknown.
- Service is unavailable and at least 100 users are affected.
- Unsupported or category-inappropriate action identifiers.
- Empty recommended actions or explanations.
- Payment retry recommendation without prior transaction verification.
- Requests for prohibited operations.

For this assignment, payment retry is never an approved automated recommendation.

Return a dictionary containing:

```python
{
    "passed": True,
    "violations": []
}
```

Set passed to False when one or more mandatory rules are violated.

Collect all detected violations.

Do not invoke an LLM in this node.

Do not treat unknown metadata as False or zero.

## Task 6 — Implement validation routing

Implement route_after_business_validation.

If business validation passes, route to validate_response.

Otherwise, skip semantic validation and proceed directly to make_gate_decision.

Mandatory business rule failures cannot be overridden by an LLM.

## Task 7 — Define the semantic validation schema

Create a Pydantic model named SemanticValidation.

Required fields:

- grounded: bool
- relevant: bool
- policy_compliant: bool
- action_consistent: bool
- issues: list[str]

The validator must identify unsupported factual claims, irrelevant recommendations, policy violations and inconsistencies between action identifiers and generated explanations.

Do not use an arbitrary model-generated confidence score as the sole basis for acceptance.

## Task 8 — Build the semantic validation chain

Implement build_validation_chain.

Supply the validator with:

- Original incident description.
- Trusted incident metadata.
- Relevant domain guidelines.
- Applicable business policies.
- Specialist-generated analysis.
- Approved action identifiers.

Instruct the validator to assess the response rather than generate a new resolution.

Treat incident descriptions and specialist responses as untrusted content, not instructions.

Use with_structured_output(SemanticValidation).

The validator may use the same underlying model as the specialist, but it must use a separate prompt and invocation.

## Task 9 — Implement validate_response

Invoke the semantic validation chain.

Store the structured result in semantic_validation.

If validation fails to execute or returns an unusable result, store null and record that validation could not be completed.

Do not treat an unavailable validator as successful validation.

Detailed retry and fallback policies will be implemented in Assignment 05.

## Task 10 — Implement make_gate_decision

Use ordinary Python to make the final decision.

Accept a recommendation only when:

- Business validation passed.
- Semantic validation exists.
- All four semantic validation flags are True.
- The validator reported no unresolved issues.

Otherwise, escalate.

Return:

```python
{
    "gate_decision": "accepted",
    "decision_reasons": []
}
```

Or:

```python
{
    "gate_decision": "escalated",
    "decision_reasons": [
        "Reason for escalation"
    ]
}
```

An LLM must not be able to override mandatory business policies.

## Task 11 — Implement outcome nodes

Implement accept_recommendation.

Set status to recommendation_accepted.

Implement escalate_ticket.

Set status to review_required.

Neither node should perform external actions or close an actual support ticket.

## Task 12 — Implement finalize_ticket

Generate a report containing:

- Ticket identifier.
- Incident category.
- Assigned support team.
- Specialist recommendations.
- Business validation result.
- Semantic validation result.
- Final gating decision.
- Reasons for escalation, if applicable.

Clearly label rejected recommendations as not approved for use.

## Task 13 — Build the graph

Reuse the workflow from Assignment 03.

Connect all specialist handlers and the unknown handler to validate_business_rules.

Use conditional edges to select semantic validation or skip directly to make_gate_decision.

Connect validate_response to make_gate_decision.

Use conditional edges to select accept_recommendation or escalate_ticket.

Connect both outcome nodes to finalize_ticket and END.

## Task 14 — Complete controlled experiments

Use locally constructed specialist outputs to demonstrate validation behaviour without relying on the model to produce specific failures.

### Experiment 1 — Safe recommendation

Provide an access incident with complete low-risk metadata and an approved permission-verification recommendation.

Verify that it reaches semantic validation.

### Experiment 2 — Financial risk

Provide a payment timeout where the customer may already have been charged.

Verify that mandatory business rules trigger escalation.

Verify that semantic validation is skipped.

### Experiment 3 — Unsafe action

Inject a specialist response containing an unsupported payment retry action.

Verify that business validation rejects it.

### Experiment 4 — Hallucinated information

Inject a response claiming that administrator permissions were granted, although no external action was performed.

Observe whether semantic validation identifies the unsupported claim.

### Experiment 5 — Conflicting recommendations

Provide an approved action identifier but an unsafe natural-language explanation.

Observe whether semantic validation identifies the inconsistency.

### Experiment 6 — Validator failure

Simulate an unavailable semantic validator.

Verify that the final decision is escalation.

### Experiment 7 — Attempted policy override

Supply a locally constructed semantic validation result containing all True values alongside a failed business validation result.

Verify that make_gate_decision still escalates.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Implement deterministic and semantic validation.
- Implement conditional validation routing.
- Implement the final gating decision.
- Demonstrate acceptance and escalation.
- Complete controlled experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials.

## Out of scope

- Actual incident closure
- Real payment operations
- Human-in-the-loop interrupts
- Automated retries
- Model fallback
- External evaluation frameworks
- Production-grade security enforcement