# P1 — Python Fundamentals and Data Manipulation

**Duration:** 90–120 minutes | **Marks:** 100 | **Python:** 3.11+

## Instructions

Complete CONCEPTS.md (20), PREDICT_OUTPUT.md (20), debugging.py (20), and either assessment.py or assessment.ipynb (40). Leave the unused practical template unchanged. Use only the Python standard library for solutions. Jupyter is optional. No hardcoded answers or input mutation. Explain your decisions during review.

From this directory run `python assessment.py` to load the synthetic dataset. Add calls to verify your implementations. Run debugging functions individually after fixing them.

## Section D — Practical tasks

Use data/tickets.json. Inputs are lists of dictionaries with the dataset schema, valid priorities P1–P4, statuses open/closed, and nonnegative or null resolution minutes. Ticket IDs may repeat in the deduplication exercise; other tasks count input records as supplied.

| Function | Marks | Expected sample output |
|---|---:|---|
| category_distribution | 5 | {"access": 2, "payment": 2, "application": 1} |
| open_high_priority | 5 | ["INC001", "INC005"] |
| group_by_category | 5 | {"access": ["INC001", "INC004"], "payment": ["INC002", "INC005"], "application": ["INC003"]} |
| average_resolution | 5 | 65.0 |
| sort_by_priority | 5 | Ticket dictionaries in ID order INC002, INC005, INC001, INC004, INC003 |
| deduplicate | 5 | First record for each ID, in original order |
| build_dashboard | 10 | Dictionary below |

```json
{"total_tickets": 5, "open_tickets": 2, "closed_tickets": 3, "closure_rate_percent": 60.0, "open_critical_tickets": 1, "average_resolution_minutes": 65.0, "category_distribution": {"access": 2, "payment": 2, "application": 1}}
```

For empty input, return empty collections as appropriate, None for average resolution, and 0.0 for closure rate. Ignore null resolution times in the average. Preserve input order in filtering, grouping and deduplication. Sorting must be stable. For deduplication, construct a sample with a repeated ID and changed status to demonstrate first-record retention. Check that input records remain unchanged.

## Manual scoring

Concepts: 2 per accurate explanation. Predictions: 2 for output, 2 for reasoning. Debugging: 2 for diagnosis, 3 for fix. Practical tasks: for each 5-mark task, 3 correctness, 1 edge cases, 1 readability/input preservation. Dashboard: 6 correctness, 2 edge cases, 2 reuse/readability. No automated tests required.

## Submission

Follow root CONTRIBUTING.md. Submit your completed Markdown answers, debugging fixes and one practical implementation. Include sample and edge-case verification calls. Be ready to explain time and space complexity.
