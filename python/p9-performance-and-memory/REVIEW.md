# P9 — Performance benchmark review

## Final benchmark review

Record actual results at two or more dataset sizes. Do not fabricate time or memory numbers.

| Dataset records | Trial | Median seconds | Peak traced bytes | Notes |
|---:|---|---:|---:|---|
| | scan | | | |
| | indexed_warm | | | |
| | indexed_cold | | | |
| | index_build | | | |
| | fingerprints_uncached | | | |
| | fingerprints_cached_cold | | | |
| | summarize_eager | | | |
| | summarize_streaming | | | |

1. Which function dominated the baseline's cumulative profile time? Provide a short excerpt from your actual profiler output.
2. Compare linear-scan cost, index build cost and warm lookup cost. When may the index not be justified?
3. Report cache hits, misses, hit rate (hits / (hits + misses)), capacity and eviction. Explain why including model_version prevents stale reuse across versions.
4. Compare eager vs streaming aggregation peak memory. Why does streaming still retain category counters?
5. Why do traced Python allocations differ from operating-system resident memory? Why is the warm index's peak not the entire size of that index?
6. What changed at larger scale? Explain why benchmarks on a small local machine do not establish production latency or capacity.
7. Demonstrate that all compared outputs remained equivalent.

**Your observations:**
