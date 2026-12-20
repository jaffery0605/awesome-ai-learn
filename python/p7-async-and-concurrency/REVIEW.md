# P7 — Async benchmark review

## Final observations

Record measurements from at least two runs. Do not make up timing data.

| Run | Mode | Limit if applicable | Seconds | Completed | Throughput | Speedup | Peak active |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

1. Explain why sequential async calls may still be slow.
2. Explain why gather returns results in input order even if completion order differs.
3. How does the semaphore affect peak active calls, throughput, and the queued requests? Does it enforce requests/tokens per minute?
4. How are model-call timeout and overall request deadline different? What happened to the timed-out mock's resource state?
5. Explain structured concurrency, timeout cancellation and explicit cancellation in the experiment.
6. What happens when a synchronous I/O call blocks the event loop? What changes with to_thread?
7. Compare threads from P6 with coroutines here. In a real AI application, what additional constraints (e.g., rate limits, tokens, CPU, connection pool) limit scaling?

**Your observations:**
