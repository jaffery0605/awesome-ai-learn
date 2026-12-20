# P8 — Testing, Logging and Packaging

**Duration:** 3–4 hours | **Marks:** 100 | **Python:** 3.11+

## Scenario

Build a small installable support-ticket triage service. A business service validates a ticket, calls an injected classifier and returns a category. A supplied deterministic mock classifier is not an actual AI model. Your work focuses on contracts, safe logging, automated tests and packaging; no API calls, credentials or cloud services.

## What to submit

- CONCEPTS.md: 10 questions (20 marks).
- PREDICT_OUTPUT.md: 5 predictions and reasoning (20 marks).
- debugging.py: 4 independent exercises (20 marks).
- Shared source files, test files and pyproject.toml: 7 practical tasks (40 marks).
- assessment.py **or** assessment.ipynb: guided manual verification, plus REVIEW.md or the final notebook review cell recording results. Do not duplicate package functions inside the notebook or script. Leave the unused guide unchanged.

**Important:** Unlike P1–P7, everyone completes the shared importable package under src/ and the automated test files under tests/. The notebook and script are alternative verification guides, not alternative package implementations. The supplied domain.py and provider.py must stay unchanged. Tests intentionally raise NotImplementedError until learners implement them; a passing empty test suite is not acceptable.

## Local setup

Open the P8 assignment directory in a terminal. Use an isolated environment, e.g. on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
```

If PowerShell execution policy blocks activation, use `.\.venv\Scripts\python.exe -m pip install -e .` and use that interpreter for subsequent commands. On macOS/Linux, activate with `source .venv/bin/activate`.

The application and tests use the standard library. Packaging requires pip and the declared setuptools/wheel build tools, which may be downloaded by pip if absent. No test framework install is needed. If build tools are already available in your environment, an offline local install can use `python -m pip install --no-build-isolation -e .`.

Do not commit .venv, build output, egg-info metadata or notebook checkpoints. This assignment includes a local .gitignore.

The initial metadata is intentionally valid, so you can install the unfinished package before writing code. For a notebook, select the same environment as the Python kernel; after editing a source module, restart the kernel to avoid stale imports. For script users, complete/enable verification functions after making shared changes and run `python assessment.py`.

## Practical tasks (40 marks)

### Task 1 — Input validation (5 marks)

**Edit:** src/support_triage/service.py

Implement validate_ticket(request). Require ticket_id to be a string matching exactly INC followed by three ASCII digits (case-sensitive, no whitespace). Require description to be a nonblank string after stripping whitespace. Return the stripped description, preserving case and internal spaces. Raise ValueError for invalid field values. Do not mutate the supplied immutable TicketRequest.

### Task 2 — Injectable classification service (6 marks)

**Edit:** src/support_triage/service.py

Implement TicketTriageService. Inject a callable classifier(description: str) -> str through the constructor. classify first validates the request, then calls the classifier exactly once with the stripped description. Require its result to be a string in ALLOWED_CATEGORIES; otherwise raise ValueError. Return TicketResult(ticket_id, category). Invalid requests must not call the provider. Propagate ProviderUnavailableError and unexpected exceptions unchanged; do not return a pretend success or hardcode categories in the service.

### Task 3 — Safe application logging (6 marks)

**Edit:** src/support_triage/service.py

Use the supplied module logger (logging.getLogger(__name__)). For each classify invocation, emit exactly one of the specified outcome events at the stated level; see the logging contract below. Carry validated ticket IDs in events after validation only. Log a category only after confirming it is an allowed value. Never log raw ticket descriptions, invalid raw IDs, invalid provider-returned values, credentials, exception text or tracebacks containing arbitrary provider data. Continue to propagate errors. Use parameterized logging where appropriate. Do not call logging.basicConfig at module import or inside library methods; application setup belongs at the CLI boundary.

### Task 4 — Validation unit tests (5 marks)

**Edit:** tests/test_validation.py

Write all supplied unittest test methods. Cover valid trimming and preserved internal whitespace, malformed IDs (wrong prefix, length, case, non-ASCII digits, extra whitespace or non-string), and blank/non-string descriptions. Use assertEqual and assertRaises, and subTest to cover several cases in one method. Assert the returned value or exception; do not just call the function. Run the validation test file in isolation from the project root.

### Task 5 — Unit tests with mocks (8 marks)

**Edit:** tests/test_service.py

Implement the five test methods using unittest.mock.Mock. Give each method a fresh mock and service (setUp is allowed). Verify returned TicketResult values and classifier.assert_called_once_with(normalized_description) on success. Verify invalid input calls no provider (assert_not_called). Use side_effect to raise ProviderUnavailableError and a separate unexpected RuntimeError, assert propagation, and verify one invocation. Verify invalid provider categories (including a non-string/unhashable value) raise ValueError; keep calls independently verifiable. Patch nothing in the network, since dependencies are injected. Do not use a real provider in these unit tests.

### Task 6 — Logging tests (5 marks)

**Edit:** tests/test_logging.py

Implement the five outcome-log test methods using unittest.TestCase.assertLogs("support_triage.service", level=...). Check the exact level and safe message for each expected event. Assert expected exceptions propagate inside the log capture context. Use a synthetic confidential description, invalid ID or provider exception message to assert that unsafe values are absent in captured messages. Do not weaken the logging assertions or attach new global handlers to the library.

### Task 7 — Packaging and CLI smoke verification (5 marks)

**Edit:** pyproject.toml, src/support_triage/cli.py, tests/test_cli.py

Use the supplied valid pyproject.toml metadata. Register the support-triage console script pointing to support_triage.cli:main, then reinstall in editable mode to refresh entry-point metadata. Implement CLI main(argv=None) with argparse: one positional JSON file path (use argparse's standard help). Configure logging at the CLI boundary with INFO and a stderr stream (never mix log text with JSON stdout). Load a UTF-8 JSON list of ticket objects; construct TicketRequest objects and call the service with mock_classify. Print exactly one JSON array of result dictionaries (ticket_id and category) in input order on success; return 0, including for []. If expected file, JSON, schema, validation or provider errors occur while processing, emit one safe ERROR event 'cli.processing_failed' (no raw data/traceback), emit no partial JSON report, and return 1; unexpected programming errors may propagate. Invalid CLI arguments are handled by argparse. Implement the two CLI tests in test_cli.py using temporary files and captured stdout. Verify the installed console command, python -m support_triage.cli, and the complete unittest suite. Record the result in REVIEW.md or the final notebook cell. Do not publish the package.


## Logging contract (Task 3)

The logger name must be support_triage.service. These are the exact messages, with validated values substituted where indicated. Every classify call emits one outcome event. Use parameterized logging and do not put arbitrary request/provider content into logs.

| Case | Level | Message |
|---|---|---|
| Success | INFO | ticket.classified ticket_id=INC001 category=access |
| Validation error | WARNING | ticket.invalid |
| ProviderUnavailableError | WARNING | ticket.provider_unavailable ticket_id=INC001 |
| Invalid provider return | ERROR | ticket.invalid_category ticket_id=INC001 |
| Unexpected provider exception | ERROR | ticket.unexpected_error ticket_id=INC001 |

The INC001/access values are examples, not hardcoded IDs or categories. Classify should not swallow errors. Distinguish a validator's ValueError, a provider exception (including provider-raised ValueError), and a bad returned category so that they produce the appropriate event. Return only allowed categories. Do not log exception strings or stack traces in this exercise: an external provider could include sensitive request content. The CLI may log its own additional safe failure event.

## Run automated tests

After implementing the tasks and writing your tests:

```bash
python -m unittest discover -s tests -v
```

Target one file during development:
```bash
python -m unittest discover -s tests -p "test_service.py" -v
```

There are 15 required test methods; all must contain meaningful assertions. Adding tests is encouraged. Run in a new process with the installed package, not by changing sys.path. The starter's incomplete tests are expected to fail. Run debugging.py demonstrations individually after fixing them.

## Expected CLI output

Task 7 registers the console entry point in pyproject.toml. Reinstall after changing the metadata:

```bash
python -m pip install -e .
support-triage data/tickets.json
python -m support_triage.cli data/tickets.json
```

Both commands should produce JSON equivalent to:

```json
[
  {
    "ticket_id": "INC001",
    "category": "access"
  },
  {
    "ticket_id": "INC002",
    "category": "payment"
  },
  {
    "ticket_id": "INC003",
    "category": "application"
  },
  {
    "ticket_id": "INC004",
    "category": "general"
  }
]
```

Order matches the input. Logs go to stderr; stdout holds the JSON report. The sample contains no private or real ticket data. Verify malformed JSON and invalid tickets fail with exit code 1 without a partial report.

## Manual scoring

Concepts: 2 marks each. Predictions: 2 output + 2 reasoning each. Debugging: 2 diagnosis + 3 repair each. Practical: up to the listed marks for correct behaviour, robust assertions, isolated mocks, safe logs, a working local package and clear evidence. Test count alone does not establish test quality; validate that the tests would fail if the implementation broke its contract.

## What's next?

P9 will focus on profiling, memory usage, caching and performance measurements. Keep CI automation and deployment as a later step; P8 provides a reliable local install-and-test workflow for that stage.
