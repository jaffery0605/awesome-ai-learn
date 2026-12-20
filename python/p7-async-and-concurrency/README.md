# P7 — Async and Concurrency

**Duration:** 2–3 hours | **Marks:** 100 | **Python:** 3.11+

## Scenario

A support/claims AI service may receive many independent requests at once. Build an asynchronous request handler and compare sequential, concurrent and bounded execution. Handle slow or failed requests and observe cancellation, including cleanup.

The model is a deterministic simulation using asyncio.sleep; a separate blocking simulation uses time.sleep. Neither contacts a real AI provider. No API keys, FastAPI, third-party libraries or internet access are required.

## Submission

- CONCEPTS.md: 10 questions (20 marks).
- PREDICT_OUTPUT.md: 5 predictions and reasoning (20 marks).
- debugging.py: 4 exercises (20 marks).
- assessment.py **or** assessment.ipynb: 7 practical tasks (40 marks). Leave the unused alternative unchanged.
- REVIEW.md or the final notebook review: actual benchmark observations.
- Keep mock_model.py and data/requests.json unchanged. Use a fresh MockAsyncModel instance for every trial, created inside the event loop.

## Run

From this assignment directory, after finishing all TODOs:

- Script: `python assessment.py` uses a guarded asyncio.run(main()) entry point.
- Notebook: run setup and each task's definition cell, then uncomment the verification examples using top-level await. Jupyter commonly has a running event loop; do not call asyncio.run inside the notebook.
- Run each debugging demonstration independently; placeholders are intentionally incomplete.

No mandatory automated tests. Verify results, resource cleanup, edge cases, and metrics manually and explain the design.

## Practical tasks (40 marks)

### Task 1 — Sequential coroutines (4 marks)

Implement run_sequential(model, jobs) as an async function. Await model.generate(job) one at a time in input order and return its list of response dictionaries. Do not create tasks or mutate the input. Empty jobs produce an empty list. Let errors propagate. Measure the elapsed time for normal_jobs and inspect model.peak_active.

### Task 2 — Concurrent execution with gather (5 marks)

Implement run_concurrent(model, jobs) using asyncio.gather on model.generate coroutines. Schedule requests concurrently and return result dictionaries in input order (not completion order). Empty input yields []. Use a fresh model and the successful normal_jobs workload for this experiment. Unexpected errors must not be converted to success; note that default gather propagates an error but does not automatically cancel every sibling task. Task 4 handles mixed outcomes using structured concurrency.

### Task 3 — Bounded concurrency (6 marks)

Implement run_bounded(model, jobs, limit). Validate limit as a positive integer, excluding bool, raising ValueError otherwise. Create exactly one shared asyncio.Semaphore for the entire invocation. Each coroutine must acquire it before calling generate and release it even if the call fails, using async with. Gather the protected coroutines and return responses in input order. Empty input returns []. Use the successful jobs for benchmarks; model.peak_active must never exceed limit. This bounds active model calls, not requests per second or total tasks waiting in memory.

### Task 4 — Request timeouts and isolated failures (7 marks)

Implement run_protected(model, jobs, limit=2, timeout=0.25). Validate limit as in Task 3; timeout must be a finite, positive number (int or float, excluding bool), otherwise raise ValueError. Use one shared semaphore and start each per-call timeout only AFTER obtaining a permit (queue wait is not included). Use asyncio.wait_for or asyncio.timeout for the model call. Return one dictionary for each input in input order: success {'request_id': ID, 'status': 'success', 'response': response_string}; timeout {'request_id': ID, 'status': 'timeout', 'error': 'model call timed out'}; mock service failure {'request_id': ID, 'status': 'failed', 'error': str(exception)}. Catch only TimeoutError and SimulatedServiceError as expected outcomes. Never swallow CancelledError. Use asyncio.TaskGroup (Python 3.11+) to create the per-job tasks: wait for the group to exit, then collect task results in input order. An unexpected exception must propagate (TaskGroup may raise ExceptionGroup and cancel sibling tasks). No retries or fallback responses are required. On normal mixed-outcome completion, model.active must be zero.

### Task 5 — Explicit request cancellation (6 marks)

Implement cancel_inflight(model, job) using a fresh model and the supplied long-running cancel_job. Call asyncio.create_task(model.generate(job)), then await model.started_event.wait() so the job has really started. Request cancellation using task.cancel(), await the task to observe its cancellation, and return {'request_id': ID, 'status': 'cancelled'} only after observing CancelledError from this intentionally cancelled child task. Verify task.cancelled() and model.active == 0; the mock's finally block releases its active slot. Do not silently treat other exceptions as successful cancellation. For this deliberate standalone demonstration, no cancellation of the containing caller is injected.

### Task 6 — Blocking SDK integration (5 marks)

Implement run_blocking_offloaded(jobs) using asyncio.to_thread to call the supplied synchronous blocking_generate function, then use gather to await those invocations concurrently. Preserve input order, return [] for empty input, and let exceptions propagate. Do not call blocking_generate directly from an async coroutine. Use normal_jobs for the result comparison. Add a manual heartbeat experiment (an async coroutine that prints a few messages separated by asyncio.sleep) running concurrently with an offloaded request. Explain why asyncio.to_thread helps blocking I/O but does not necessarily speed up pure-Python CPU work on GIL-enabled CPython, and why cancellation of the awaiter cannot forcibly stop an already-running worker thread.

### Task 7 — Benchmark and interpret (7 marks)

Implement benchmark(jobs, limit=2) for nonempty successful jobs and a valid limit. Compare four runs in order: sequential, concurrent, bounded, offloaded. Use a fresh MockAsyncModel for each of the first three runs. Time the full awaited function with perf_counter and verify its ordered results equal the sequential baseline; raise ValueError if they differ. Return a list of dictionaries with mode ('sequential', 'concurrent', 'bounded', 'offloaded'), seconds, completed, throughput (completed/seconds), speedup (sequential seconds / current seconds) and peak_active (measured from the model for the first three runs; None for offloaded since the blocking worker has no such instrumentation). Use actual unrounded timings for calculations; if any duration is zero, return None for divisions by zero. Run at least twice; record observations, not guaranteed timing targets. In your final demonstration also show the mixed-outcome report with Task 4 and explicit cancellation with Task 5.

## Expected behaviour and sample outputs

### Successful runs

All four benchmark modes must return the same ordered response dictionaries. Each has request_id and response ("RESOLVED: " followed by the given prompt).

| Request ID | Response |
|---|---|
| REQ001 | RESOLVED: Check VPN access. |
| REQ002 | RESOLVED: Investigate claim payment. |
| REQ003 | RESOLVED: Explain password reset. |
| REQ004 | RESOLVED: Check device compliance. |
| REQ005 | RESOLVED: Find escalation guidance. |
| REQ006 | RESOLVED: Review login failure. |

The total simulated waiting time is 1.04 seconds; the longest isolated call is 0.24 seconds. These are input characteristics, **not** benchmark commitments. For sequential normal jobs, peak_active is 1. For unbounded concurrent normal jobs, six calls normally overlap with these simulated delays. For limit=2, peak_active must be at most 2 (normally 2 for this workload). An empty workload has zero active calls. All successful trials finish with active=0.

### Mixed outcomes

Using failure_jobs, limit=2, timeout=0.25 seconds, the expected logical result is:

| Request | Status | Response or error |
|---|---|---|
| MIX001 | success | RESOLVED: Check service health. |
| MIX002 | timeout | model call timed out |
| MIX003 | failed | MIX003: mock service unavailable |
| MIX004 | success | RESOLVED: Review device status. |

The deliberately slow job takes 0.80 seconds and should be cancelled by the call timeout under normal scheduling. The semaphore limits active calls to two. Active count is zero after the group finishes. Timeout and task timings are scheduler-dependent; on an unusually stalled host repeat the experiment or use larger time gaps to inspect the behaviour.

### Explicit cancellation

Use the supplied cancel_job with a fresh model. Expected return:
```json
{"request_id":"CAN001","status":"cancelled"}
```
The ID is in model.cancelled and model.finished, and active is zero. The cancellation is cooperative; it is delivered at an await point.

## Metrics and scope

Throughput = completed requests / elapsed seconds. Speedup = matching sequential duration / measured duration. Sequential speedup is 1 if its elapsed time is nonzero. The offloaded path uses the default thread pool and does not report peak thread count. No fixed time or speedup is required. This small local experiment does not measure real network latency, server capacity, token usage, or production rate limits. Semaphores bound in-flight calls; they do not themselves enforce requests per minute or provide backpressure for unbounded input.

## Manual review and scoring

Concepts: 2 per accurate explanation; predictions: 2 for output and 2 for reasoning; debugging: 2 for diagnosis and 3 for repair. Practical: up to each task's stated marks for correct behaviour, concurrency limits, proper error propagation and cleanup, and interpretation. Demonstrate invalid limit/timeout values, empty inputs, completed task results, expected mixed failures, explicit cancellation and a responsive event loop. Never award marks based solely on speedup.

## What's next?

P8 will add unit testing, structured logging and Python packaging so that service code can be verified and maintained as it evolves.
