# P6 — Benchmark observations

## Final review — write your observations

Use your own measured results rather than invented numbers.

1. Record two benchmark runs (worker count, seconds, throughput and speedup).
2. Which execution mode helped the simulated I/O workload? Why?
3. For CPU work, did threads or processes help? Relate the result to the GIL, processor availability and overhead. If processes were slower, explain why that is plausible.
4. Explain the race-condition result and why the shared lock fixes it.
5. Explain why a process worker must be importable and why the main guard matters on spawn-based platforms.
6. In an actual AI service, how could model rate limits and worker capacity influence your choice of concurrency?

**Your observations:**
