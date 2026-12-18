# Assignment 01 — Model Invocation

## Objective

Understand how to initialize a chat model using LangChain, send input to a Large Language Model and inspect its response.

## Business scenario

Support engineers receive lengthy incident descriptions. Develop a simple application that summarizes these descriptions without introducing unsupported information.

## Concepts to learn

- LangChain chat models
- Model initialization
- Environment variables
- Model invocation
- Temperature
- AIMessage
- Input and output tokens
- Response metadata
- Basic exception handling

## Setup

Use Python 3.11 or later.

Create a virtual environment and install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Create a .env file from the shared .env.example and configure your API key and model name.

Model invocation requires valid credentials and may incur API charges.

## Task 1 — Load configuration

Implement load_config.

Load the environment variables using python-dotenv.

Read:

- OPENAI_API_KEY
- OPENAI_MODEL
- TEMPERATURE

Validate that the API key is available.

Do not print or hardcode credentials.

## Task 2 — Initialize the model

Implement initialize_model.

Use ChatOpenAI from langchain_openai.

Configure the model name and temperature using the loaded configuration.

Return the initialized model.

## Task 3 — Invoke the model

Implement summarize_ticket.

Construct a simple string instruction asking the model to summarize the supplied ticket description in no more than three sentences.

Instruct the model not to invent information or recommend unsupported resolutions.

Use the invoke method.

Return the complete model response rather than only its content.

Do not use ChatPromptTemplate yet.

## Task 4 — Inspect the response

Implement inspect_response.

Print:

- Response object type
- Generated content
- Response metadata
- Usage metadata
- Input tokens
- Output tokens
- Total tokens

Handle missing metadata gracefully.

Understand the difference between the response object and its generated text.

## Task 5 — Execute the application

Use the following sample incident:

```python
ticket = """
Since approximately 9 AM, multiple support engineers
have been unable to access the payment dashboard.
The application displays an AUTH-403 error.
Users can access other applications normally.
Restarting the browser did not resolve the issue.
No changes to user permissions have been confirmed.
"""
```

Initialize the model, summarize the ticket and inspect the response.

## Expected behaviour

The summary should retain:

- Payment dashboard access issue
- AUTH-403 error
- Multiple affected support engineers
- Browser restart did not resolve the issue

The model should not claim that a permission change caused the incident because the description does not establish that fact.

Exact wording may vary between executions.

## Task 6 — Experiment with temperature

If your selected model supports temperature configuration, execute the same input three times for each value:

- 0.0
- 0.5
- 1.0

Compare the responses.

Observe whether wording, consistency and factual accuracy change.

Do not assume that temperature zero guarantees deterministic responses.

If the selected model does not support configurable temperature, document the limitation.

## Task 7 — Experiment with input length

Execute the summarizer with:

- A short incident description
- A longer incident description
- An empty incident description

Compare token usage where available.

Add input validation to reject empty descriptions before invoking the model.

## Task 8 — Handle failures

Add basic exception handling around model execution.

Explore how the application should respond to:

- Missing API key
- Invalid credentials
- Rate limits
- Network or model availability failures

Do not intentionally generate excessive requests to trigger rate limits.

Never silently report a failed invocation as successful.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate successful model invocation.
- Inspect response and usage metadata.
- Complete the experiments.
- Answer INTERVIEW.md.
- Do not commit credentials.
- Keep the unused implementation template unchanged.

## Useful documentation

- https://docs.langchain.com/oss/python/langchain/models
- https://docs.langchain.com/oss/python/integrations/chat/openai
- https://docs.langchain.com/oss/python/langchain/messages

## Out of scope

- Prompt templates
- Structured outputs
- Output parsers
- LangGraph
- Tool calling
- RAG
- Evaluation frameworks