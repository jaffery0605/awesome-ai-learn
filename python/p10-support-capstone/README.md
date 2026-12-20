# P10 · Support ticket triage capstone

A support team receives a nightly export of IT and claims incidents. Engineers need a suggested knowledge article for each eligible ticket and a clear outcome when a suggestion is unavailable. Build a local, installable Python service. All records are synthetic. The supplied classifier and catalogue run offline. No tickets are modified or closed.

Allow 6–8 hours across several sessions. Use Python 3.11+ and the standard library. Choose your architecture. Only the public function, command and output contracts are fixed.

## Getting started

From this assignment directory in PowerShell, run

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -e .
    python -m unittest discover -s tests -v

On macOS or Linux use source .venv/bin/activate for activation. Installation may download build tools. The supplied acceptance test initially reports NotImplementedError. Read data/expected.json and src/triage_capstone/simulator.py first. Leave both, the other fixtures and tests/test_contract.py unchanged.

Both submission paths implement the package in src/ and add tests in tests/. Choose assessment.py or assessment.ipynb for experiments. Notebook users should select the same environment, open this directory as the working directory, use top-level await and restart after editing imported code. Complete REVIEW.md and follow the repository contribution guidelines for your learner branch.

## Project rubric · 100 marks

### 1. Read and validate tickets · 15 marks

Read UTF-8 JSON Lines incrementally with a generator and a context manager. Skip blank lines. Preserve one-based physical line numbers. Each object requires strings id, priority and description. Strip all three and uppercase id and priority. An ID must match INC plus exactly three ASCII digits. Accept P1 through P4 and a nonblank description. Ignore extra fields. Malformed JSON, non-objects and invalid fields yield invalid. Only the first valid occurrence of each normalized ID is eligible. Later valid occurrences yield duplicate. A failed or timed-out first valid occurrence still owns its ID.

### 2. Design an injectable service · 10 marks

Keep the public process signature in pipeline.py. Accept interchangeable objects exposing the supplied classify and lookup methods. Use the normalized ID and stripped description when classifying. Keep business rules separate from file handling and command setup. Demonstrate a replacement classifier in a test. Explain one design pattern or principle you used and one abstraction you decided to leave out.

### 3. Control concurrency and failures · 20 marks

Use asynchronous concurrency with at most limit active classifier calls. Independent eligible records should overlap when limit allows it. Bound the number of queued tasks as well, using batches or a worker queue of your choosing. Preserve input order in the report. Use a reusable decorator for retries. Retry only TemporaryFailure up to attempts total calls including the first. Exhaustion yields failed. Start a fresh timeout in seconds for each call after acquiring capacity. A timeout yields timeout immediately with no further retries. Isolate these expected failures. Propagate unexpected errors and caller cancellation after cleaning up child tasks and permits. Reject invalid settings before processing with ValueError. Limit and attempts must be positive integers excluding bool. Timeout must be a positive finite int or float excluding bool.

### 4. Retrieve and cache articles · 10 marks

For each successful classification, call the supplied blocking catalogue lookup off the event-loop thread. Use a bounded Least Recently Used (LRU) cache with capacity 16, scoped to a run and keyed by catalogue version and category. Cache missing results too. A matching article yields suggested. A missing article yields review. No real model, network service or process pool is needed. Explain when concurrent misses can cause repeated work and how a production service might handle that.

### 5. Deliver the command and diagnostic logs · 15 marks

After installation run

    triage-batch data/tickets.jsonl data/articles.json

Also support python -m triage_capstone.cli with the same arguments. On success write one JSON array to stdout and return exit code 0, even with individual failed tickets. On unreadable input, invalid catalogue JSON or a fatal processing exception, emit a safe ERROR on stderr, no partial report and return 1. Let argparse handle usage errors. Configure logs at the command boundary. For each completed row log its line number, status and attempt count, using INFO for suggested and WARNING for other outcomes. Never include raw request text, invalid IDs, exception details or credentials in logs.

Each output object has exactly five keys. Use line for physical line number, id for normalized ticket ID (null on invalid rows), status for the lowercase outcome, article for the article ID (null unless suggested), and attempts for actual classifier calls including timed-out calls (zero for invalid or duplicate). Empty input returns []. See data/expected.json for the complete default run.

### 6. Prove correctness · 20 marks

Run the supplied check and add at least eight meaningful unittest methods. Cover malformed or empty input, corrected IDs after rejection, normalized duplicates, retry boundaries, timeout cleanup, concurrency limits, cache reuse and safe logs. Also show how a replacement classifier behaves. You may combine related checks. Use isolated state, small deterministic inputs and assertions. Avoid rigid timing thresholds. Use temporary files for new test cases.

### 7. Measure and defend decisions · 10 marks

Complete the review from observed results. Compare limits 1, 2 and 4 on the same input with fresh dependencies. Report median wall time across three trials each, observed peak classifier calls, outcome totals and any output differences. Profile one run or measure peak traced Python memory separately. Explain what grows with input size even when work is bounded. There is no speed target. Marks reward sound reasoning and evidence.

## Sample acceptance criteria

Under normal scheduling the nine records produce four suggestions, one duplicate, one invalid record, one timeout, one exhausted failure and one review. The classifier receives nine calls in total. The fifth line is invalid, so the corrected INC004 on line nine is eligible. The provider's delays are synthetic. The default deadline separates normal calls (0.03 seconds) from the slow call (1.5 seconds).

## Final demonstration

Show the command, a passing test run, the mixed outcomes and your benchmark. Explain what should change if the provider introduces a requests-per-minute quota. Describe the smallest change needed to add a second provider. Keep your answers in REVIEW.md.
