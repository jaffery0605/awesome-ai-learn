# P2 — Functions, Comprehensions and Exception Handling

Python 3.11+. Allow 90–120 minutes. No third-party packages in solutions. Jupyter is optional for notebook users.

## Submission (100 marks)
- CONCEPTS.md: 10 answers × 2 marks.
- PREDICT_OUTPUT.md: 5 predictions with explanations × 4 marks.
- debugging.py: 4 fixes with explanations × 5 marks.
- assessment.py OR assessment.ipynb: seven tasks below (40 marks). Leave unused alternative unchanged.

## Practical tasks
1. **Load (5):** read UTF-8 JSON. Root must be a list, otherwise raise ValueError. Let FileNotFoundError and JSONDecodeError propagate.
2. **Normalize (8):** require a dictionary with ticket_id, category, priority, status, each a nonempty string after stripping whitespace. Normalize ID and priority to uppercase, category and status to lowercase. Categories: access, payment, application; priorities P1–P4; statuses open, closed. Raise InvalidTicketError for invalid records. Return a new dictionary containing the four normalized fields only.
3. **Partition (7):** return (valid, rejected). Catch only InvalidTicketError per record. Rejections contain zero-based index and a nonempty reason string. Preserve order.
4. **Deduplicate (5):** keep first normalized record per ID, preserve order.
5. **Filter (5):** keyword-only optional status and priority filters; None means no filter. Both supplied means AND. Inputs use normalized values. Use a comprehension.
6. **Summarize (4):** count normalized categories, empty input returns {}.
7. **Pipeline (6):** load, partition, deduplicate, filter open P1, summarize unique valid records. Return report with keys below. Do not mutate input records or hardcode results.

Expected report for data/tickets.json (rejection reason wording may differ):
```json
{"total_records":7,"valid_records":4,"rejected_records":3,"duplicates_removed":1,"unique_records":3,"open_p1_ids":["INC006"],"category_counts":{"access":1,"payment":2},"rejections":[{"index":2,"reason":"Invalid priority"},{"index":3,"reason":"Missing status"},{"index":4,"reason":"Invalid category type"}]}
```

## Edge cases
Empty list, all invalid, repeated IDs with different casing, non-dictionary records, whitespace-only fields, missing file, malformed JSON, wrong root type. Empty list yields zero counts and empty collections. Do not silently swallow unexpected errors.

## Run
From this assignment directory: `python assessment.py`. Notebook users open assessment.ipynb in this directory. Run debugging functions independently with representative inputs.

## Review
Explain exception boundaries, function contracts, default argument behaviour, why deduplication follows normalization, and how you would reuse these functions as AI tools. No solutions are supplied. Manual review checks correctness, edge cases and readability.
