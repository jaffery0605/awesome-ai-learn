# Assignment 03 — Structured Outputs

## Objective

Understand how to extract structured information from LLM responses using JSON, Pydantic, output parsers and model-integrated structured outputs.

## Business scenario

Support tickets arrive as unstructured natural language descriptions.

Develop a component that classifies incidents and extracts relevant information into a predefined schema that downstream applications can consume.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Reuse the model configuration from Assignment 01.

Complete either workflow.py or workflow.ipynb.

## Task 1 — Define the output schema

Create a Pydantic BaseModel named IncidentAnalysis.

| Field | Data type | Constraint |
|---|---|---|
| category | Literal | access, payment, application, general |
| error_code | str or None | Null if not explicitly provided |
| summary | str | Between 1 and 300 characters |
| affected_users | int or None | Non-negative or null |
| missing_information | list[str] | Information required for further investigation |
| recommended_steps | list[str] | Between 1 and 3 recommendations |

Use Field to provide meaningful descriptions and applicable validation constraints.

Do not assign arbitrary values when information is unavailable.

All fields should be required in the output, but error_code and affected_users may contain null.

## Task 2 — Understand Pydantic validation

Implement demonstrate_validation.

Manually construct an IncidentAnalysis object using valid data.

Print:

- The Pydantic object
- The dictionary representation using model_dump()
- The JSON representation using model_dump_json()
- The generated schema using model_json_schema()

Attempt to construct objects with:

- An unsupported category
- A negative affected_users value
- An empty summary
- More than three recommended steps
- A missing required field

Catch ValidationError and inspect the validation details.

## Task 3 — Generate unstructured output

Implement generate_unstructured_response.

Ask the model to analyse an incident using a normal natural language prompt.

Print the generated response and its Python type.

Identify the difficulties involved in extracting individual fields reliably.

## Task 4 — Generate JSON output manually

Implement generate_json_response.

Instruct the model to return a JSON object containing the fields defined in IncidentAnalysis.

Use json.loads() to parse the generated content.

Handle JSONDecodeError.

Pass the parsed dictionary to IncidentAnalysis.model_validate().

Observe the difference between valid JSON and valid business data.

Do not use regular expressions to silently repair arbitrary malformed responses.

## Task 5 — Use JsonOutputParser

Implement generate_with_json_parser.

Initialize JsonOutputParser.

Use get_format_instructions() to obtain output formatting instructions.

Include these instructions in the prompt.

Invoke the model and parse its response.

Inspect the returned Python object.

Understand that JSON parsing alone does not guarantee Pydantic schema validation.

## Task 6 — Use PydanticOutputParser

Implement generate_with_pydantic_parser.

Initialize PydanticOutputParser with IncidentAnalysis.

Include the parser's formatting instructions in the prompt.

Invoke the model and parse the response.

Inspect the returned Pydantic object.

Handle parsing and validation failures.

## Task 7 — Use model-integrated structured output

Implement generate_with_structured_output.

Configure the model using:

```python
model.with_structured_output(IncidentAnalysis)
```

Invoke the configured model with the incident analysis instructions.

Inspect the returned object and access its individual fields.

Explore include_raw=True to inspect:

- raw
- parsed
- parsing_error

The structured output mechanism depends on the selected model and provider.

## Task 8 — Execute sample incidents

Use the following incidents:

```python
incidents = [
    "Five support engineers cannot access the payment dashboard. The application displays AUTH-403.",
    "A customer payment transaction timed out. The customer may have been charged. Error PAY-202.",
    "The application returns APP-503. Approximately 120 users are affected.",
    "How can I update my notification preferences?",
    "The application is not working properly."
]
```

Expected categories:

| Incident | Category |
|---|---|
| Dashboard access denied | access |
| Payment timeout | payment |
| Application unavailable | application |
| Notification preferences | general |
| Application not working | application |

Classify incidents according to the primary reported issue, not simply the application name.

For example, access denied on a payment dashboard is an access incident.

Do not invent error codes or affected-user counts.

## Task 9 — Compare approaches

Execute the same incidents using:

- Manual JSON parsing
- JsonOutputParser
- PydanticOutputParser
- with_structured_output()

Compare output types, schema compliance, error handling and implementation complexity.

Record observations in INTERVIEW.md.

## Task 10 — Experiment with invalid outputs

Use locally constructed responses to simulate:

- Invalid JSON syntax
- Valid JSON with an unsupported category
- Missing required fields
- Incorrect data types
- Negative affected-user counts
- Too many recommended steps

Identify which parsing or validation mechanisms detect each problem.

## Task 11 — Explore factual correctness

Provide the following incident:

"The application is unavailable. The number of affected users is unknown."

Observe whether the model returns null for affected_users.

Explain why a schema-valid response can still contain incorrect or hallucinated information.

Schema validation is not factual validation.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Define and demonstrate the Pydantic schema.
- Implement all four structured output approaches.
- Handle parsing and validation errors.
- Complete the experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials.

## Useful documentation

- https://docs.langchain.com/oss/python/langchain/models
- https://reference.langchain.com/python/langchain-core/output_parsers/
- https://docs.pydantic.dev/latest/concepts/models/

## Out of scope

- LangChain runnable chains
- LangGraph routing
- Tool calling
- Automated retries
- Production guardrails
- Evaluation frameworks