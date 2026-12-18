# Assignment 04 — Building Chains

## Objective

Understand how to compose prompts, models, output parsers and custom Python functions into reusable pipelines using LangChain Expression Language (LCEL).

## Business scenario

Develop a support ticket analysis application that summarizes incidents, classifies them and recommends troubleshooting steps.

Explore sequential and parallel execution approaches.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Reuse the model configuration from Assignment 01.

Complete either workflow.py or workflow.ipynb.

## Task 1 — Build a basic chain

Implement build_summary_chain.

Create a ChatPromptTemplate that accepts incident_description.

Instruct the model to summarize the incident in no more than three sentences without inventing information.

Combine the following components using the pipe operator:

```python
prompt | model | output_parser
```

Use StrOutputParser as the output parser.

Invoke the chain with a dictionary containing incident_description.

Inspect the returned object and its Python type.

## Task 2 — Build a classification chain

Implement build_classification_chain.

Reuse the IncidentAnalysis Pydantic schema from Assignment 03.

Create a prompt that classifies the incident and extracts relevant information.

Combine the prompt with a model configured using with_structured_output().

The chain should return an IncidentAnalysis object.

Do not add StrOutputParser after a model that already returns a Pydantic object.

## Task 3 — Build a recommendation chain

Implement build_recommendation_chain.

Create a prompt that accepts incident_description and recommends up to three safe troubleshooting steps.

Use StrOutputParser to return text.

Do not claim that troubleshooting actions have already been performed.

Do not recommend retrying financial transactions without verifying their previous status.

## Task 4 — Build a sequential chain

Implement build_sequential_chain.

The workflow should:

1. Accept the original incident description.
2. Generate an incident summary.
3. Convert the summary into a dictionary containing a summary field.
4. Pass the dictionary to a recommendation prompt.
5. Generate troubleshooting recommendations based on the summary.

Use RunnableLambda to transform the summary string into the dictionary expected by the next prompt.

Observe how the output of one component becomes the input of the next component.

## Task 5 — Build a parallel chain

Implement build_parallel_chain.

Use RunnableParallel to execute the following independent chains:

- Summary chain
- Classification chain
- Recommendation chain

All three branches should receive the same original input.

The final output should contain:

```python
{
    "summary": "...",
    "classification": IncidentAnalysis(...),
    "recommendations": "..."
}
```

Inspect the type of each returned field.

## Task 6 — Preserve the original input

Implement build_enriched_chain.

Use RunnablePassthrough.assign() to preserve the original incident_description while adding the generated summary.

The output should resemble:

```python
{
    "incident_description": "Original incident description",
    "summary": "Generated incident summary"
}
```

Extend the chain to include classification and recommendations.

Understand that assign() operates on dictionary inputs.

## Task 7 — Integrate custom Python logic

Implement normalize_incident.

The function should:

- Accept a dictionary containing incident_description.
- Remove unnecessary leading and trailing whitespace.
- Normalize repeated whitespace.
- Reject empty descriptions.
- Preserve any additional input fields.

Wrap this function using RunnableLambda and place it before the parallel chain.

Implement format_report to convert the combined chain output into a readable support report.

Convert Pydantic objects using model_dump() when necessary.

Wrap format_report using RunnableLambda and place it after the parallel chain.

## Task 8 — Execute sample incidents

Use the following incidents:

```python
incidents = [
    {
        "incident_description":
            "Five support engineers cannot access the payment dashboard. Error AUTH-403."
    },
    {
        "incident_description":
            "A payment transaction timed out, but the customer may have been charged. Error PAY-202."
    },
    {
        "incident_description":
            "The application returns APP-503. Approximately 120 users are affected."
    }
]
```

Execute the sequential, parallel and enriched chains.

Inspect the intermediate and final output types.

## Task 9 — Experiment with chain execution

### Experiment 1 — Manual execution versus LCEL

Execute the prompt, model and output parser separately.

Implement the equivalent operation using the pipe operator.

Compare readability and reusability.

### Experiment 2 — Sequential versus parallel execution

Measure execution time using time.perf_counter().

For a fair comparison, execute the same summary, classification and recommendation chains sequentially and through RunnableParallel.

Use identical inputs and model configurations.

Repeat the experiment where API costs permit.

Do not assume that parallel execution always reduces latency.

### Experiment 3 — Input and output mismatch

Temporarily connect a component that returns a string to a RunnableLambda that expects a dictionary.

Observe the exception.

Restore the correct input transformation.

### Experiment 4 — Preserve original information

Compare recommendations generated using only the incident summary against recommendations generated using the original incident description.

Identify whether summarization removes important information.

### Experiment 5 — Parallel branch failure

Temporarily replace one parallel branch with a RunnableLambda that raises RuntimeError.

Observe how the combined invocation behaves.

Explain why a failed parallel branch must not be silently reported as successful.

Restore the original branch.

### Experiment 6 — Empty input

Pass an empty incident description to the complete chain.

Verify that normalize_incident rejects it before making any model calls.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Implement sequential and parallel chains.
- Demonstrate RunnableLambda and RunnablePassthrough.
- Compare execution times.
- Complete the experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials.

## Useful documentation

- https://reference.langchain.com/python/langchain-core/runnables/
- https://docs.langchain.com/oss/python/langchain/models

## Out of scope

- LangGraph orchestration
- Conditional agent routing
- Tool calling
- Persistent memory
- Advanced asynchronous execution
- Automated evaluation