# Assignment 05 — Model Execution and Concurrency

## Objective

Understand synchronous, asynchronous, batch and streaming execution in LangChain and learn how to control concurrent LLM requests.

## Business scenario

A support team receives multiple incidents simultaneously.

Develop an incident summarization component that can process multiple tickets efficiently while handling individual failures.

## Setup

Install the shared dependencies:

```bash
pip install -r ../requirements.txt
```

Reuse the model configuration from Assignment 01 and the summary chain from Assignment 04.

Complete either workflow.py or workflow.ipynb.

## Task 1 — Build the summary chain

Create a reusable chain using:

- ChatPromptTemplate
- ChatOpenAI
- StrOutputParser

The chain should accept incident_description and return a concise incident summary.

Do not initialize a new model for every request.

## Task 2 — Synchronous execution

Implement execute_single.

Use chain.invoke() to process one incident.

Measure execution time using time.perf_counter().

Implement execute_sequential.

Process multiple incidents using a normal Python for loop.

Preserve the ticket identifier alongside each response.

Measure the total execution time.

## Task 3 — Batch execution

Implement execute_batch.

Use chain.batch() to process multiple incidents.

Configure maximum concurrency:

```python
config={"max_concurrency": 2}
```

Preserve the relationship between the original tickets and their responses.

Observe whether the returned results follow the original input order.

Understand that batch() does not necessarily send all inputs in a single provider API request.

## Task 4 — Asynchronous execution

Implement execute_async_single using chain.ainvoke().

Implement execute_async_batch using chain.abatch().

Use await to consume the responses.

For Python scripts, use asyncio.run() to execute the asynchronous entry point.

For Jupyter notebooks, use top-level await.

Do not call asyncio.run() inside an already running notebook event loop.

## Task 5 — Manual asynchronous concurrency

Implement execute_with_gather.

Use asyncio.gather() to schedule multiple ainvoke() operations.

Use asyncio.Semaphore to limit concurrent model invocations.

The semaphore should be shared by all tasks within the execution.

Measure the total execution time.

Compare this implementation with abatch().

## Task 6 — Synchronous streaming

Implement execute_stream.

Use chain.stream() to consume incremental text chunks.

Print chunks as they arrive.

Accumulate the chunks to reconstruct the complete response.

Measure:

- Time to first non-empty chunk
- Total response time

Understand that streaming improves perceived responsiveness but does not necessarily reduce total generation time.

## Task 7 — Asynchronous streaming

Implement execute_async_stream.

Use chain.astream() with async for.

Accumulate and return the generated response.

Compare synchronous and asynchronous streaming.

## Task 8 — Handle individual batch failures

Use batch() or abatch() with:

```python
return_exceptions=True
```

Inspect each returned item.

Distinguish successful responses from exceptions.

Associate failed responses with their original ticket identifiers.

Use a locally simulated failure to demonstrate this behaviour.

Do not intentionally trigger provider rate limits.

## Task 9 — Create a local execution simulator

Create a RunnableLambda that simulates processing an incident using asyncio.sleep().

Use an asynchronous function for the simulation.

Configure the simulated processing time for each incident.

Use ainvoke(), abatch() and asyncio.gather() to compare execution behaviour without consuming model API credits.

Temporarily make one incident raise RuntimeError to demonstrate failure handling.

## Task 10 — Execute sample incidents

Use the following sample inputs:

```python
tickets = [
    {
        "ticket_id": "INC012",
        "incident_description": "Unable to login after resetting my password."
    },
    {
        "ticket_id": "INC013",
        "incident_description": "Payment transaction timed out. Error PAY-202."
    },
    {
        "ticket_id": "INC014",
        "incident_description": "Application unavailable. Error APP-503."
    },
    {
        "ticket_id": "INC015",
        "incident_description": "Payment dashboard access denied. Error AUTH-403."
    },
    {
        "ticket_id": "INC016",
        "incident_description": "Application intermittently returns APP-504."
    },
    {
        "ticket_id": "INC017",
        "incident_description": "Unable to update notification preferences."
    }
]
```

Execute the tickets using sequential, batch and asynchronous approaches.

Use the local simulator for repeated experiments to avoid unnecessary API costs.

## Task 11 — Compare concurrency limits

Using the local simulator, execute the same six tickets with maximum concurrency values:

- 1
- 2
- 3
- 6

Record:

- Total execution time
- Average individual processing latency
- Successful tickets
- Failed tickets
- Throughput in tickets per second

Calculate throughput as successful tickets divided by total elapsed time.

Do not calculate average individual latency by dividing total batch duration by the number of tickets.

Measure individual request durations separately.

## Task 12 — Explore execution failures

Simulate a failure for INC014.

Execute the batch with return_exceptions=False.

Repeat with return_exceptions=True.

Observe whether successful responses remain accessible to the caller.

Do not assume that raising an exception automatically cancels every other in-flight operation.

## Submission requirements

- Complete either workflow.py or workflow.ipynb.
- Demonstrate synchronous and asynchronous execution.
- Demonstrate batch processing.
- Demonstrate streaming.
- Implement concurrency limits.
- Demonstrate individual failure handling.
- Complete the local simulation experiments.
- Answer INTERVIEW.md.
- Do not commit API credentials.

## Useful documentation

- https://docs.langchain.com/oss/python/langchain/models
- https://reference.langchain.com/python/langchain-core/runnables/
- https://docs.python.org/3/library/asyncio.html

## Out of scope

- Distributed rate limiting
- Exponential backoff
- Circuit breakers
- FastAPI integration
- Distributed workers
- Production load testing
- Automated LLM evaluation