# Stage 01 — Intelligent Support Ticket Workflow with LangGraph

## 1. Business scenario

An enterprise support team receives incidents related to claims processing, payments, authentication and application failures.

Support engineers currently perform several manual activities:

- Understand incident descriptions.
- Classify incidents into appropriate categories.
- Assess severity based on business impact.
- Route incidents to responsible support teams.
- Identify possible resolutions.
- Decide whether incidents require further investigation or escalation.

This manual process increases triage time and can lead to inconsistent decisions.

Your objective is to develop an intelligent support ticket workflow using LangGraph that automates these activities while respecting predefined business policies.

The application must recommend resolutions or escalations. It must not automatically close tickets or perform real-world actions.

## 2. Learning objectives

By completing this assignment, you will understand:

- LangGraph fundamentals.
- StateGraph and shared state management.
- TypedDict and Pydantic.
- Nodes and edges.
- Conditional routing.
- Structured Large Language Model (LLM) outputs.
- Deterministic and non-deterministic workflows.
- Business rule enforcement.
- Graph execution and visualization.
- Node-level debugging.
- Workflow evaluation and failure analysis.

## 3. Implementation options

You may complete this assignment using either Python scripts or Jupyter Notebooks.

### Option A — Python scripts

Complete:

- `workflow.py`
- `evaluate.py`

### Option B — Jupyter Notebooks

Complete:

- `workflow.ipynb`
- `evaluate.ipynb`

You are not required to complete both options.

Both implementation options have identical functional requirements and evaluation criteria.

Keep the unused implementation templates unchanged.

## 4. Project structure

```text
stage-01-langgraph-workflow/
├── README.md
├── INTERVIEW.md
├── RESULTS.md
├── requirements.txt
├── .env.example
├── workflow.py
├── workflow.ipynb
├── evaluate.py
├── evaluate.ipynb
├── data/
│   ├── incidents.json
│   ├── resolution_guidelines.json
│   └── severity_policy.json
└── evaluation/
    └── evaluation_dataset.json
```

## 5. Environment setup

Create a virtual environment.

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and configure your model credentials.

Never commit actual API keys or credentials.

For notebook-based implementation, launch JupyterLab:

```bash
jupyter lab
```

## 6. Input data

### incidents.json

Contains sample incidents for development and debugging.

Each incident includes:

| Field | Description |
|---|---|
| incident_id | Unique incident identifier |
| description | Natural-language incident description |
| affected_users | Number of affected users |
| service_available | Whether the service is available |
| workaround_available | Whether an alternative solution exists |
| financial_risk | Whether potential financial loss exists |

Some incidents intentionally contain missing information.

Do not assume that missing information means zero impact or no financial risk.

### resolution_guidelines.json

Contains category-specific resolution guidelines, error codes and responsible support teams.

Use only the provided guidelines when recommending resolutions.

### severity_policy.json

Contains severity assessment rules, Service Level Agreements (SLAs) and mandatory escalation conditions.

Business decisions must follow these policies.

### evaluation_dataset.json

Contains independent evaluation incidents and expected workflow decisions.

Do not use expected evaluation outputs as inputs to the workflow or include them in model prompts.

## 7. Expected workflow

```mermaid
flowchart TD
    START --> Receive
    Receive --> Classify
    Classify --> Severity
    Severity --> Route

    Route --> Claims
    Route --> Payments
    Route --> Authentication
    Route --> Application
    Route --> Unknown

    Claims --> Validate
    Payments --> Validate
    Authentication --> Validate
    Application --> Validate
    Unknown --> Validate

    Validate --> Finalize
    Finalize --> END
```

You must implement this workflow using LangGraph StateGraph.

Routing must be based on graph state rather than hardcoded incident identifiers.

## 8. Implementation requirements

### Task 1 — Data loading and input validation

- Load incident data, resolution guidelines and severity policies.
- Define an incident input schema using Pydantic.
- Validate field types and required identifiers.
- Reject invalid values such as negative affected-user counts.
- Handle nullable business-impact fields.
- Distinguish invalid input from valid input containing insufficient information.

### Task 2 — Define graph state

Create a shared state using TypedDict.

The state should contain the information required for:

- Original incident input.
- Classification results.
- Extracted error code.
- General enquiry identification.
- Severity assessment.
- Assigned support team.
- Recommended resolution.
- Supporting guideline codes.
- Escalation decision.
- Escalation reasons.
- Final workflow response.

Each node should return the state updates it is responsible for.

Avoid unnecessary global mutable variables.

### Task 3 — Incident classification

Implement an LLM-based classification node.

Supported categories:

- `claims`
- `payments`
- `authentication`
- `application`
- `unknown`

Use Pydantic and structured model output to extract:

- Incident category.
- Explicitly reported error code, if available.
- Whether the incident is a general enquiry.
- A brief classification explanation.

The model must not invent an error code when one is not present.

An incident can mention multiple business domains. Classify it according to the primary reported problem.

For example, an access-denied error on a payment dashboard is primarily an authentication issue.

### Task 4 — Severity assessment

Implement severity assessment using deterministic business rules.

Supported priorities:

| Priority | Meaning |
|---|---|
| P1 | Critical service outage |
| P2 | Major disruption or financial risk |
| P3 | Limited operational impact |
| P4 | General enquiry |
| UNDETERMINED | Insufficient impact information |

Apply the rules defined in `severity_policy.json`.

Evaluate P1 and P2 conditions first. If neither is established and required impact information is missing, return UNDETERMINED before considering P4 and P3.

Do not use an LLM to determine severity.

The workaround field may provide additional context but must not override the supplied severity policy.

### Task 5 — Conditional routing

Implement a routing function that reads the classified category from graph state.

Route incidents to the corresponding handler:

| Category | Handler |
|---|---|
| claims | Claims handler |
| payments | Payments handler |
| authentication | Authentication handler |
| application | Application handler |
| unknown | Manual triage handler |

Use LangGraph conditional edges.

Only the selected category handler should execute for an incident.

### Task 6 — Category-specific handlers

Implement handlers that receive the incident and relevant category guidelines.

For supported incidents:

- Identify applicable resolution guidelines.
- Generate an appropriate resolution recommendation.
- Return supporting guideline codes.
- Assign the responsible support team.

For unsupported incidents:

- Acknowledge insufficient information.
- Avoid unsupported recommendations.
- Recommend manual investigation.

You may reuse a common handler function internally to avoid unnecessary code duplication.

Do not implement vector search, external tools or Retrieval-Augmented Generation (RAG) in this assignment.

### Task 7 — Resolution validation and escalation

Implement a deterministic validation node.

The workflow must recommend escalation when:

- The priority is P1, P2 or UNDETERMINED.
- The category is unknown.
- Financial risk is present.
- Required business-impact information is missing.
- No supported resolution is available.
- An applicable guideline requires mandatory escalation.

Validate that returned guideline codes exist in the selected category's guidelines.

A valid guideline code alone does not prove that every statement in a generated resolution is correct. Evaluate semantic correctness separately during manual evaluation.

Collect applicable escalation reasons rather than returning only a Boolean decision.

An LLM-generated recommendation must not override mandatory business rules.

### Task 8 — Finalize the workflow

Return a structured final response.

Example:

```json
{
  "incident_id": "INC003",
  "category": "authentication",
  "error_code": null,
  "priority": "P3",
  "assigned_team": "Identity and Access Management",
  "recommended_resolution": "Use the approved self-service account recovery process.",
  "supporting_guideline_codes": [
    "AUTH-423"
  ],
  "requires_escalation": false,
  "escalation_reasons": [],
  "status": "RESOLUTION_RECOMMENDED"
}
```

Supported final statuses:

- `RESOLUTION_RECOMMENDED`
- `ESCALATION_RECOMMENDED`

An incident may have a recommended resolution and still require escalation.

A resolution recommendation does not mean that the incident has been resolved.

### Task 9 — Build and compile the graph

Use LangGraph to:

- Initialize StateGraph.
- Register all required nodes.
- Define normal edges.
- Define conditional edges.
- Connect START and END.
- Compile the workflow.

Do not replace graph orchestration with a single sequential Python function.

### Task 10 — Graph execution and debugging

Execute the compiled graph using:

- `invoke()`
- `stream()`

Demonstrate:

- Final workflow output.
- Intermediate node outputs.
- State updates.
- Conditional routing.
- Escalation decisions.

Generate a Mermaid representation of your graph.

Include the graph representation or diagram in your results.

### Task 11 — Basic failure handling

Handle foreseeable failures, including:

- Invalid incident input.
- Missing business-impact information.
- Invalid model output.
- Unsupported incident categories.
- Missing resolution guidelines.
- Model invocation failures.

Do not silently convert a failed model invocation into a successful resolution.

Return a safe escalation recommendation for valid incidents when model-dependent processing cannot be completed.

Invalid input should be rejected with an appropriate validation error.

## 9. Evaluation requirements

Implement evaluation using the supplied evaluation dataset.

### Mandatory metrics

| Metric | Purpose |
|---|---|
| Classification accuracy | Correct incident category |
| Macro F1-score | Classification performance across categories |
| Severity accuracy | Correct priority |
| Routing accuracy | Correct handler execution |
| Escalation precision | Correct escalation recommendations |
| Escalation recall | Detection of incidents requiring escalation |
| Workflow completion rate | Successful workflow executions |
| Average workflow latency | Execution performance |
| Token consumption | Model input and output token usage |

Calculate classification metrics using the predefined category set.

Treat escalation as a binary classification problem, where requiring escalation is the positive class.

Calculate routing accuracy using the actual executed handler, not only the predicted category.

Record model failures separately. A fallback escalation is a valid safety outcome but must not hide the underlying execution failure.

Do not silently exclude failed incidents from evaluation.

If token usage is unavailable from the model response, report it as unavailable rather than inventing values.

### Confusion matrix

Generate a confusion matrix for incident classification.

Analyze which categories are frequently confused and explain possible reasons.

### Manual resolution evaluation

Review at least five generated resolution recommendations, including both resolution and escalation cases.

Evaluate whether:

- The recommendation is supported by the supplied guidelines.
- The recommendation addresses the reported incident.
- Mandatory escalation rules are respected.
- Unsupported actions or information are introduced.

Record your observations in `RESULTS.md`.

## 10. Mandatory experiments

### Experiment 1 — Standard incidents

Execute incidents with clear descriptions and complete business-impact information.

Observe classification, severity and routing decisions.

### Experiment 2 — Ambiguous incidents

Execute incidents with unclear descriptions or overlapping business terminology.

Observe whether the classification node selects an appropriate category or recommends manual triage.

### Experiment 3 — Missing information

Execute incidents containing missing impact fields.

Verify that missing information does not lead to unsafe resolution recommendations.

### Experiment 4 — Financial risk and critical outages

Execute incidents involving financial risk or major service disruption.

Verify that mandatory escalation rules cannot be overridden by model-generated recommendations.

### Experiment 5 — Prompt improvement

Evaluate your initial classification prompt.

Modify the prompt based on development incidents and observed weaknesses, then compare the results.

Keep the model and evaluation dataset unchanged.

Record the prompt changes and their impact.

Avoid repeatedly tuning against the evaluation dataset. If you use evaluation results to guide further changes, disclose that limitation.

## 11. Running the assignment

For Python-based implementation:

```bash
python workflow.py
python evaluate.py
```

For notebook-based implementation:

1. Open `workflow.ipynb`.
2. Complete the implementation.
3. Restart the kernel and run all cells.
4. Open `evaluate.ipynb`.
5. Load the completed workflow using the provided notebook integration mechanism.
6. Execute all evaluation cells.

The evaluation notebook must not depend on variables remaining in another notebook's kernel.

## 12. Submission requirements

Complete the selected implementation format and submit:

- Working LangGraph workflow.
- Evaluation implementation.
- Actual evaluation results.
- Graph visualization.
- Failure analysis.
- Completed `RESULTS.md`.
- Completed `INTERVIEW.md`.

Follow the contribution instructions in the repository's root `CONTRIBUTING.md`.

Do not modify the original datasets or business policies to improve evaluation scores.

Do not hardcode expected answers, incident identifiers or metric values.

Do not commit credentials, virtual environments or unnecessary generated artifacts.

## 13. Review expectations

During the review, you should be able to explain:

- Why LangGraph was used.
- How shared state works.
- How conditional routing works.
- Which components are deterministic and which are model-driven.
- How business policies override model recommendations.
- How workflow failures are handled.
- How evaluation metrics were calculated.
- What limitations exist in the implementation.
- How the workflow could be improved.

There are no predefined minimum evaluation scores.

Your ability to understand the implementation, interpret actual results and explain engineering decisions is more important than achieving perfect metrics.

## 14. Out of scope

The following concepts will be introduced in later assignments:

- Autonomous agent execution loops.
- Tool calling and ToolNode.
- Conversation memory.
- Checkpointing and persistence.
- Human-in-the-Loop approval workflows.
- Multi-agent orchestration.
- Model Context Protocol (MCP).
- RAG integration.
- FastAPI and production deployment.

Focus on understanding controlled LangGraph workflows before progressing to more autonomous agentic systems.