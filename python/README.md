# Python Engineering for AI

Build a support-ticket service in stages. Start by turning ticket records into a dashboard. By the capstone, you’ll have an installable application that handles concurrent requests, recovers from temporary failures and suggests knowledge articles.

**[Start with P1](./p1-python-fundamentals/README.md)** · [Submission guidelines](../CONTRIBUTING.md)

## Before you start

- Use Python 3.11 or newer. Check your version with `python --version`.
- You should be comfortable running a Python file, writing a loop and working with lists and dictionaries.
- Use Git and a GitHub account to submit your work. Jupyter is optional.
- The exercises use synthetic data and simulated services. You can complete the track without model credentials or paid services. P8 and P10 include local package installation instructions.

## Assessment roadmap

Work through the assessments in order. Each link opens the assignment brief, including its setup, expected behaviour and scoring.

| Level | Assessment | What you’ll build or demonstrate |
| --- | --- | --- |
| P1 | [Python fundamentals](./p1-python-fundamentals/README.md) | Group, filter and deduplicate tickets to build a dashboard. |
| P2 | [Functions and exceptions](./p2-functions-and-exceptions/README.md) | Normalize incoming records and explain why each rejected ticket failed validation. |
| P3 | [Object-oriented programming](./p3-oop/README.md) | Model the ticket lifecycle and protect its history against invalid transitions. |
| P4 | [SOLID principles and design patterns](./p4-solid-and-design-patterns/README.md) | Add a model provider without changing the service that calls it. |
| P5 | [Decorators, generators and context managers](./p5-decorators-generators-context-managers/README.md) | Stream requests in batches, time calls, retry temporary failures and release resources. |
| P6 | [Threading and multiprocessing](./p6-threading-and-multiprocessing/README.md) | Compare threads and processes, reproduce a lost update and fix it with a lock. |
| P7 | [Async and concurrency](./p7-async-and-concurrency/README.md) | Limit concurrent calls, handle timeouts and verify cancellation cleanup. |
| P8 | [Testing, logging and packaging](./p8-testing-logging-packaging/README.md) | Package a ticket classifier, test it with mocks and keep sensitive data out of logs. |
| P9 | [Performance and memory](./p9-performance-and-memory/README.md) | Profile document lookups and measure the costs and benefits of indexing, caching and streaming. |
| P10 | [Support ticket capstone](./p10-support-capstone/README.md) | Deliver a tested command-line application and defend your design using measured results. |

## How to complete an assessment

1. Open the assessment directory and read its README. Inspect the sample input and predict what should happen before coding.
2. Complete the required files below. Where you have a choice, use either `assessment.py` or `assessment.ipynb` and leave the unused alternative unchanged.
3. Run the assignment from its own directory. For notebooks, restart the kernel and run all cells in order. Verify the sample output and at least one edge case.
4. Follow the [repository contribution guidelines](../CONTRIBUTING.md) to submit from your fork to your assigned learner branch. Keep the folder structure intact and check the pull request’s target branch before submitting.

### What to submit

For **P1–P9**, complete `CONCEPTS.md`, `PREDICT_OUTPUT.md` and `debugging.py` alongside the practical work.

| Level | Practical work |
| --- | --- |
| P1–P5 | Complete your chosen script or notebook with verification calls. |
| P6 | Complete your chosen format and the shared `process_runner.py` exercise. |
| P7 and P9 | Complete your chosen script or notebook and include your measurements. |
| P8 | Implement the package in `src/`, write the tests in `tests/` and complete `pyproject.toml`. Use your chosen script or notebook for verification. |
| P10 | Implement the shared package, pass the supplied acceptance check and add at least eight tests. Use your chosen format for experiments and complete `REVIEW.md`. |

For **P6–P9**, record observations in `REVIEW.md` or the notebook’s final review cell. Keep generated workloads, virtual environments and build output out of Git.

## How scoring works

Each assessment carries **100 marks**. P1–P9 allocate 20 each to concepts, output prediction and debugging, plus 40 to practical work. P10 uses a [project rubric](./p10-support-capstone/README.md) covering the complete application.

Come prepared to walk through one request, explain a failure you handled and show how you verified the result. For performance exercises, explain what you measured, what changed and what the optimization cost in time or memory.
