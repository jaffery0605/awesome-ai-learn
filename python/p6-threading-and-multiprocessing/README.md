# P6 — Threading and Multiprocessing

**Duration:** 2–3 hours | **Marks:** 100 | **Python:** 3.11+ (use a conventional GIL-enabled CPython build for the intended comparison)

## Scenario

Simulate concurrent enterprise support/claims requests. Compare blocking I/O, pure-Python CPU work and synchronized shared state. The provided I/O worker sleeps to imitate remote latency; the CPU worker counts primes to imitate CPU-heavy processing. Neither is a real model API or a real document-processing algorithm. No network calls or third-party packages are required.

## Submission

- CONCEPTS.md: 10 questions (20 marks).
- PREDICT_OUTPUT.md: 5 predictions and reasoning (20 marks).
- debugging.py: 4 independent exercises (20 marks).
- assessment.py **or** assessment.ipynb: Tasks 1–3 and 5–7. Leave the unused alternative unchanged.
- **Both tracks:** implement Task 4 in process_runner.py. This one shared exercise makes multiprocessing importable and portable, including for Windows/Jupyter. Leave workers.py, the runner bridge and the main guard unchanged.
- Record the benchmark observations in the provided REVIEW.md or the notebook's final review cell. Do not hardcode results.

## Run

Open a terminal or notebook with its working directory set to this assignment directory. The supplied mock workloads are loaded from data/workloads.json.

- For the script: complete assessment.py and process_runner.py, then run `python assessment.py`. The incomplete template intentionally raises NotImplementedError.
- For the notebook: run setup, fill each task's cell, complete Task 4 in the shared file, and uncomment manual checks. The supplied run_process_trial starts a fresh normal script interpreter so the worker itself is importable and the notebook's main module is not used as the worker target. All Task 4 progress is stored in process_runner.py.
- In either format, run debugging demonstrations individually after fixing them.

No mandatory automated tests. Demonstrate correct output, edge cases, observed metrics and explain your decisions.

## Practical tasks (40 marks)

### Task 1 — Sequential execution (4 marks)

Implement run_sequential(worker, jobs): invoke the supplied worker once for each job, in input order, and return a list of its result dictionaries. Do not mutate the inputs. Let exceptions propagate. Empty jobs return []. Measure elapsed wall-clock time around a call with io_work and the supplied I/O jobs; retain this as a baseline.

### Task 2 — Thread pool execution (6 marks)

Implement run_thread_pool(worker, jobs, max_workers). Reject max_workers unless it is a positive integer (exclude bool), raising ValueError. Use ThreadPoolExecutor with a context manager and map to execute jobs concurrently, returning a list in input order. Do not return unresolved futures or mutate input. Empty jobs return []; worker exceptions propagate. Try both the I/O and CPU workers. Inspect PID (process identifier) and thread_name.

### Task 3 — Futures and isolated request failures (6 marks)

Implement run_thread_report(jobs, max_workers) for the supplied io_work. Validate max_workers using the same contract as Task 2. Submit each job separately, associate each Future with its job ID, and collect it via as_completed and result. Return {"successful": [...], "failed": [...]}; successful entries are complete result dictionaries, failed entries are {"job_id": original ID, "error": str(exception)}. Catch only SimulatedServiceError for individual jobs and continue collecting the rest. Any other exception propagates. The order within each list reflects collection order and is not fixed. Empty input returns two empty lists.

### Task 4 — Process pool execution (7 marks)

Complete run_processes in the shared process_runner.py file, regardless of whether you choose the script or notebook. Reject invalid max_workers with ValueError using the Task 2 contract. Use ProcessPoolExecutor with a context manager, explicit mp.get_context("spawn"), and the importable cpu_work function. Return results in input order; an empty input returns []; exceptions must propagate out of run_processes. Do not create pools at module import time or submit notebook-local functions. Leave the supplied subprocess bridge and __main__ guard unchanged. The bridge raises RuntimeError in the parent if the child fails, preserving the child traceback in its message.

### Task 5 — Deliberately reproduce a race condition (6 marks)

Implement demonstrate_race(increments=10). Require a positive integer excluding bool; invalid values raise ValueError. Start exactly two threading.Thread workers sharing an integer counter initially zero. Each repeats a read-modify-write increment increments times. For a reproducible lost update, use one threading.Barrier(2, timeout=5): after reading the shared counter, both threads must rendezvous before writing their local value plus one; both rendezvous a second time after writing before the next iteration. Do not acquire a lock here. Start both threads before joining both. Return the final counter. For increments=10, the logically intended count is 20, but this deliberately forced interleaving produces 10. This is a teaching simulation, not a claim that unprotected increments always fail.

### Task 6 — Synchronize shared state with a lock (5 marks)

Implement demonstrate_lock(increments=10) with the same argument validation and two threading.Thread workers. Use one shared threading.Lock and protect the entire read-modify-write sequence using with lock. Start both threads before joining both and return the final counter. Do not reuse the barriers from Task 5 or wait at a barrier while holding a lock. Expected result is exactly 2 * increments.

### Task 7 — Benchmark and interpret (6 marks)

Implement benchmark(io_jobs, cpu_jobs, max_workers=2) with nonempty valid jobs and a valid worker count. Measure each full execution using perf_counter: sequential I/O, threaded I/O, sequential CPU, threaded CPU, process CPU (via run_process_trial). Return five dictionaries, in that order, containing workload ('io' or 'cpu'), mode ('sequential', 'threads' or 'processes'), seconds, completed (number of results), throughput (completed/seconds), and speedup (matching workload's sequential seconds / measured seconds). Use unrounded elapsed values for calculations; if a timer ever returns zero, report None for divisions by zero. Compare every result's (job_id, result) pair to the matching sequential baseline; ignore PID/thread metadata and raise ValueError if results differ. Include pool setup/teardown and, for the process trial, the bridge's extra interpreter launch and JSON transport in measured time. Do not assume a fixed speedup. Repeat the benchmark at least twice and write your observations in the final review.

## Expected output

The sequential and threaded I/O results should contain the same job IDs and result strings in order. Each I/O result is "RESOLVED: " plus the corresponding prompt. The sum of supplied sleep durations is 1.04 seconds, so sequential I/O typically takes at least about that time; scheduling and environment affect actual measurements.

For the failure-report workload, ERR001 and ERR003 succeed and ERR002 fails with "ERR002: mock service unavailable". Do not assume collection order for different runs.

For CPU work, ignore PID and thread-name fields when comparing result values:

| Job ID | Inclusive upper limit | Prime count |
|---|---:|---:|
| CPU001 | 160000 | 14683 |
| CPU002 | 180000 | 16342 |
| CPU003 | 190000 | 17170 |
| CPU004 | 210000 | 18807 |

Threads within one interpreter normally share a PID. CPU work submitted to the process pool runs in child process PIDs, although not every worker is guaranteed to receive a job.

The forced race returns 10 for demonstrate_race(10); the lock-protected version returns 20. Treat this engineered race differently from an uncontrolled real-world race, whose outcome depends on scheduling.

For benchmark rows, throughput is completed jobs per second; speedup compares against the same workload's sequential baseline. A speedup below 1 means slower execution. Sequential mode has speedup 1 when duration is nonzero. Results depend on hardware, Python build, CPU limits, job size, OS and startup overhead. Do not award or deduct marks for a specific timing or speedup. This is a small local experiment, not a production performance benchmark.

## Review and scoring

Concepts: 2 marks per accurate explanation. Predictions: 2 for output and 2 for reasoning. Debugging: 2 for diagnosis and 3 for repair. Practical: up to the stated marks for correct behaviour, result equivalence, bounded parallel workers, correct synchronization, and honest interpretation. Verify empty inputs and invalid parameters as specified. Demonstrate that exceptions are observed, not silently discarded.

## What's next?

P7 will use asynchronous I/O and an event loop to compare asyncio tasks, bounded concurrency, timeouts and cancellation with this synchronous thread/process approach.
