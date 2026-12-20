# P5 — Decorators, Generators and Context Managers

**Duration:** 2–3 hours | **Marks:** 100 | **Python:** 3.11+

## Scenario

Build a synchronous, simulated request-processing pipeline for an enterprise support AI service. Requests are stored one JSON object per line in a JSON Lines (JSONL) file. Process them lazily, group them into batches, model transient failures, measure execution time, simulate response chunks and release a resource safely.

Everything runs locally with the Python standard library. No real AI model, network calls, paid service, threads or async code. The supplied MockModelSession deliberately fails the first configured number of attempts for each unique request ID.

## How to complete

- CONCEPTS.md: 10 questions (20 marks).
- PREDICT_OUTPUT.md: 5 predictions with reasoning (20 marks).
- debugging.py: 4 independent exercises (20 marks).
- assessment.py **or** assessment.ipynb: 7 practical tasks (40 marks). Leave the alternative unchanged.
- Use Python 3.11+ only. Jupyter is optional. Open the notebook from this assignment directory, run setup, then complete and verify each task. For the script, complete the TODOs and add manual verification before running `python assessment.py`.
- The original starter intentionally raises NotImplementedError. Keep the supplied mock class and exception unchanged. Write and explain your own implementation. Do not hardcode the expected report.
- Run each debugging demonstration individually. Manual verification is sufficient; automated tests are not required.

## Processing flow

```text
requests.jsonl
  -> lazy reader -> one batch at a time -> managed model session
  -> timed(retry(...)(generate)) -> simulated response chunks
  -> summary report and guaranteed resource cleanup
```

JSONL records have three fields: request_id (unique in the supplied input), prompt (nonblank string), failures_before_success (nonnegative integer). This assignment assumes valid configuration values at the pipeline level. Individual helpers must handle their specified invalid inputs.

## Practical tasks (40 marks)

### Task 1 — Lazy request reader (6 marks)

Implement iter_requests(path) as a generator using yield. Open the UTF-8 JSON Lines file inside the generator, parse one nonblank line at a time and yield the decoded dictionary. Skip blank lines and let FileNotFoundError, JSONDecodeError and other unexpected errors propagate. Reject a decoded non-dictionary record with ValueError. Do not read all lines or build a list of all records. Use with to close the file; closing the generator early must also release the file. The provided dataset contains valid request objects.

### Task 2 — Reusable batch generator (6 marks)

Implement batched(items, size) using yield. Accept any iterable (including a generator); size must be a positive integer, excluding bool. Raise ValueError otherwise when iteration begins. Yield new lists of at most size items, preserve order, include the final partial batch, and yield nothing for empty input. Do not convert the complete input to a list or consume the next batch in advance.

### Task 3 — Simulated text streaming (5 marks)

Implement stream_chunks(text, chunk_size) as a generator. Yield consecutive slices of at most chunk_size Python string characters (not model tokens or bytes), preserving every character including spaces. A positive integer excluding bool is required; raise ValueError for invalid sizes when iterated. Empty text produces no chunks. The last chunk may be shorter. Joining the chunks must reproduce the original string exactly. This is a simulation of streaming an already-generated response; it is not real model token streaming.

### Task 4 — Execution timing decorator (6 marks)

Implement timed(func) as a decorator for ordinary synchronous functions. Its wrapper accepts arbitrary positional and keyword arguments, calls the original function exactly once, returns its original result and preserves its metadata with functools.wraps. Use perf_counter to measure wall-clock elapsed time in milliseconds. Print one line 'function_name elapsed_ms=<number>' on success and failure (rounding is optional; the number is nonnegative). Do not suppress exceptions. Use this on normal functions, not generators: timing generator construction alone would not measure iteration.

### Task 5 — Parameterized retry decorator (7 marks)

Implement retry(max_attempts) as a decorator factory for ordinary synchronous functions. Validate max_attempts immediately when creating the decorator: a positive integer excluding bool is required; otherwise raise ValueError. Its wrapper forwards positional and keyword arguments, preserves metadata with wraps, returns immediately on success, and retries only TransientModelError. max_attempts includes the initial call, so max_attempts=1 never retries. On the final temporary failure, re-raise the last exception. All other exceptions propagate immediately without retry. No sleeps, real network calls, or fallback responses are needed here. Each invocation has its own retry counter.

### Task 6 — Resource context manager (5 marks)

Use the supplied contextmanager decorator to implement managed_session(session). Call session.open() once before yielding the same session; close it exactly once in a finally block after a successful open, regardless of whether the with block succeeds or raises. If open fails, do not close an externally opened session. Do not suppress errors from the with block. Do not alter MockModelSession.

### Task 7 — Integrated processing pipeline (5 marks)

Implement process_requests using valid configuration values and a fresh supplied MockModelSession. Open one managed session for the run (even for an empty input file). Read through iter_requests and batched, in input order, without eagerly loading all input records. Use closing(iter_requests(path)) to guarantee early generator cleanup. Wrap the session's generate method with retry(max_attempts) inside timed so one timing line covers the whole logical request, including retries. For each successful response, count its simulated chunks using stream_chunks(response, chunk_size), then append a result dictionary with request_id, response, chunk_count and attempts (from session.attempts). Return the list of results. Exhausted retries, bad JSON and non-transient exceptions must propagate; both resources must be released. Do not catch errors merely to return a fake success. Only the final report is accumulated in memory; real large-scale systems may stream or persist that report instead.

## Expected demonstration

Manual checks for the helpers:

- Batching range(5) with size 2 yields [[0, 1], [2, 3], [4]].
- Chunking "hello world" with size 4 yields ["hell", "o wo", "rld"].
- Timing produces variable elapsed-time measurements, not fixed expected numbers.
- A fresh session handling a request with failures_before_success=2 succeeds on attempt 3 when max_attempts=3.
- An exhausted retry propagates TransientModelError; ValueError is never retried.

Run the integrated pipeline with its defaults (batch_size=2, chunk_size=12, max_attempts=3), a fresh session and data/requests.jsonl. Batch sizes are 2, 2, 1. Five timing lines should appear; each measures the full logical model call, including its retries. The report must preserve the original request order.

| Request ID | Response | Chunk count | Attempts |
|---|---|---:|---:|
| REQ001 | RESOLUTION: Check VPN access. | 3 | 1 |
| REQ002 | RESOLUTION: Investigate payment timeout. | 4 | 2 |
| REQ003 | RESOLUTION: Explain the password reset policy. | 4 | 3 |
| REQ004 | RESOLUTION: Review device compliance. | 4 | 1 |
| REQ005 | RESOLUTION: Find the claim escalation process. | 4 | 2 |

After the run: is_open is False, open_count is 1 and close_count is 1. A separate run with max_attempts=1 should raise TransientModelError on REQ002; the session must still be closed. Use a new session for each run because the provided mock counts attempts cumulatively per request ID.

## Manual verification and review

Demonstrate empty input, invalid sizes, generator laziness and early closure, final partial batches, exact chunk reconstruction, timing on errors, retry exhaustion and non-retryable errors. Show resource cleanup on both successful and failed requests. Optional: use a temporary JSONL file to simulate a malformed line, blank lines or an empty file.

Concepts: 2 marks each. Predictions: 2 marks for output and 2 for reasoning. Debugging: 2 marks for diagnosis and 3 for repair. Practical: up to the stated marks for correct behaviour, lazy processing, exception semantics, cleanup, readability and verification. The reviewer may try additional inputs.

## Interview review

Be ready to discuss why a generator may not reduce memory if its outputs are immediately collected in a list, why retrying non-transient failures is dangerous, how decorators preserve function contracts, why timing a generator object differs from timing iteration, and how context managers guarantee cleanup. Follow the repository contribution instructions.

## What's next?

This version remains synchronous. P6 will explore threads and processes to compare concurrent input/output work with CPU-intensive processing, and P7 will introduce asynchronous workflows.
