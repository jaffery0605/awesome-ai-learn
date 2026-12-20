# P9 — Performance and Memory

**Duration:** 2–3 hours | **Marks:** 100 | **Python:** 3.11+

## Scenario

Build and measure exact document-ID retrieval over synthetic support/claims knowledge records. Compare a straightforward scan against an index, profile a bottleneck, cache repeated deterministic computations and aggregate a file without loading everything.

The provided mock_fingerprint is artificial repeated CPU work, not an embedding model or a security primitive. This is exact ID lookup, not semantic search or a complete RAG pipeline. No real tickets, network calls or external dependencies.

## Submission

- CONCEPTS.md: 10 questions (20 marks).
- PREDICT_OUTPUT.md: 5 predictions with reasoning (20 marks).
- debugging.py: 4 independent exercises (20 marks).
- assessment.py **or** assessment.ipynb: 7 practical tasks (40 marks). Leave unused alternative unchanged.
- REVIEW.md or final notebook review: actual performance and memory observations.
- Keep supplied performance_helpers.py, generate_workload.py and sample data unchanged. Do not hardcode expected outputs.

## Run

Open this assignment directory. Complete each TODO before running the supplied script, `python assessment.py`, or run the notebook setup and separate task/verification cells. The starter intentionally raises NotImplementedError. Run each debugging demo separately after fixing it. No mandatory automated tests, but correctness comparisons and edge checks are required.

Sample data is included so you can start without generation. For meaningful measurements create a deterministic, larger JSON Lines (JSONL) corpus:

```bash
python generate_workload.py --records 2000 --queries 200 --output-dir generated-small
python generate_workload.py --records 20000 --queries 500 --output-dir generated
```

The generator will not overwrite an existing corpus or query file. Use new directory names if repeating generation. The local .gitignore excludes generated* directories, cached bytecode, profiler dumps and notebook checkpoints. For slower machines choose a smaller dataset; maximum generation is capped at 100,000 records and 2,000 lookups. No fixed speedup is required, and do not commit large generated datasets.

## Tasks (40 marks)

### Task 1 — Linear-search baseline (5 marks)

Implement scan_lookup(records, document_id) by scanning the list in order until the first matching document_id. Return that record's content string, or None if missing. Implement scan_many(records, query_ids) to return one result per query in the original query order, including repeats and missing values. Do not build an index, sort, mutate inputs or cache in this baseline. Assume the supplied records conform to the dataset schema.

### Task 2 — Dictionary-index optimization (6 marks)

Implement build_index(records) returning document_id -> content. Preserve the FIRST record for repeated IDs to match the baseline exactly. Implement indexed_many(index, query_ids) using dictionary lookup, preserving query order and returning None for missing IDs. Do not rescan source records during queries or modify the input. Measure both the cost of building the index and the query-only benefit later; average-case dictionary lookup is not a claim of guaranteed worst-case constant time.

### Task 3 — Profile a real code path (5 marks)

Implement profile_call(func, *args, **kwargs) using cProfile.Profile. Run the callable once, preserving its original result and exceptions. Ensure the profiler is disabled in finally even if the callable raises. Create a pstats.Stats report in io.StringIO, sort by cumulative time, include the 15 most relevant rows, and return (result, report_text). Profile scan_many and indexed_many on the same generated corpus and queries (build the warm index before profiling indexed_many). Identify the expensive functions from the report. Profiler timings are diagnostic rather than clean benchmark timings.

### Task 4 — Bounded LRU cache (7 marks)

Implement make_cached_fingerprint(transform=mock_fingerprint, maxsize=128). Reject nonpositive or non-integer maxsize (including bool) with ValueError. Return an independently created callable decorated with functools.lru_cache(maxsize=maxsize). Its two arguments must be model_version and text; both are part of the cache key. Delegate to the injected transform and return its immutable result. Use the exposed cache_info() and cache_clear() methods. Verify that repeated requests hit the cache, a version change misses, a small cache evicts the least recently used entry, and clearing the cache resets stored values and counters. This cache is process-local; no TTL, shared cache or tenant-sensitive data is implemented.

### Task 5 — Memory-efficient document aggregation (6 marks)

Implement summarize_eager(path) and summarize_streaming(path). Return the same {'total_records': count, 'category_counts': category-to-count dictionary}. Eager must use the supplied load_records to materialize the entire list before summarizing. Streaming must open the file with with, decode/process a single nonblank line at a time, and retain only counters; do not materialize all records or their content. Count all records including repeated IDs (unlike the lookup index). Skip blank lines, return zero/empty counts for an empty file, and propagate malformed JSON/file errors. Assume decoded records have the expected schema. Measure the difference in peak Python allocation in Task 7.

### Task 6 — Separate timing and memory measurement (6 marks)

Implement measure_time(func, *args, repeat=3, **kwargs) to invoke func repeat times, time each full invocation with perf_counter, and return {'samples_seconds': [...], 'median_seconds': median_of_samples}. Validate repeat as a positive integer excluding bool. Do not time print, profiling or tracemalloc; results need not be retained between repetitions. Implement measure_peak_bytes(func, *args, **kwargs) to run it once with tracemalloc, return the peak traced Python bytes from get_traced_memory, and stop tracing in finally. If tracing is already active, raise RuntimeError rather than disrupting unrelated tracing. Both helpers must propagate callable errors. Peak traced bytes are not total process resident memory and exclude allocations made before tracing starts.

### Task 7 — Benchmark and interpret (5 marks)

Implement benchmark(documents_path, queries_path, repeat=3). Load records and queries once outside the in-memory lookup timers. Build one warm index outside the warm-query timer. Measure seven named trials: scan, indexed_warm, indexed_cold (build and query), fingerprints_uncached, fingerprints_cached_cold (new maxsize=128 wrapper each invocation), summarize_eager, summarize_streaming. Return one dict per trial with name, median_seconds and peak_bytes using the independent helpers. In cold trials include index/cache construction in both measurements; warm index measurements exclude preexisting storage, so also report index_build as an eighth row measuring build_index alone. Before measuring, verify scan and both indexed outputs are identical, cached and uncached fingerprints are identical, and eager/streaming totals match. Raise ValueError if a comparison fails. Use the supplied generator for a larger workload and compare at least two sizes. Record concrete measurements, the sample cache hit/miss counters and the time/memory trade-offs in REVIEW.md or notebook. No minimum speedup is required.


## Expected sample behaviour

The bundled sample has seven records and six distinct document IDs. One repeated ID has a later, different content value. Both lookup implementations must select the first content for that ID. Aggregation counts all seven records.

For the given lookup IDs:

| Query | Expected content |
|---|---|
| KB000002 | Blocked claim payments require an incident reference. |
| KB000006 | Escalate repeated application failures to the owning team. |
| KB999999 | None |
| KB000001 | Employees can reset passwords through self-service. |
| KB000002 | Blocked claim payments require an incident reference. |

Expected summary:
```json
{"total_records": 7, "category_counts": {"access": 2, "payment": 2, "application": 2, "general": 1}}
```

For the six cache requests with a fresh maxsize=128 wrapper: 3 hits, 3 misses, current size 3, hit rate 0.5. In the eviction demonstration A, B, A, C, B with one version and maxsize=2: 1 hit, 4 misses, size 2. Clearing the cache resets hits, misses and size. Compare fingerprint results instead of hardcoding hashes.

## Benchmark methodology

The index build requires additional time and memory, while dictionary lookups generally provide average-case constant-time search. Cold-index timing includes build cost; warm-query timing excludes it. Cache trials use the same requests; every measured cold-cache call starts with an empty wrapper. Do not repeatedly time an already-warmed cache and describe it as cold.

Use separate timing, profiling and allocation measurements. Timings vary with operating system, CPU, Python build, file-system cache, background processes and workload. Peak traced Python bytes are not the entire process's resident set size (RSS). The input list and warm index may be present before tracing, so their storage is excluded; the separate index_build trial captures allocations made while building it. The streaming summary retains a category counter whose memory depends on the number of categories, rather than one object per input record.

## Manual scoring

Concepts: 2 marks each. Predictions: 2 output + 2 reasoning. Debugging: 2 diagnosis + 3 repair. Practical: up to the listed marks for correct outputs, fair measurements, bounded caching, streaming and justified interpretations. Do not grade by a particular timing or memory number. Explain when an optimization would not be useful.

## What's next?

P10 is the capstone: combine clean design, fault handling, concurrent request processing, testing, logging, packaging and performance awareness into a single integrated Python project.
