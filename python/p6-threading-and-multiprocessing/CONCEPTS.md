# Section A — Concepts (20 marks)

Each answer is worth 2 marks. Explain in your own words.

## Q1. What is the difference between concurrency and parallelism? Give one AI-service example of each.

**Your answer:**


## Q2. How do threads and processes differ with respect to memory, process isolation and startup overhead?

**Your answer:**


## Q3. What is the Global Interpreter Lock (GIL) in conventional GIL-enabled CPython? Why can it limit CPU-bound Python threads while still allowing other threads during blocking I/O? Note that free-threaded builds can behave differently.

**Your answer:**


## Q4. When would you use ThreadPoolExecutor versus ProcessPoolExecutor? Why is an actual performance measurement important?

**Your answer:**


## Q5. Explain start() versus run() versus join() for threading.Thread.

**Your answer:**


## Q6. What is a Future? Compare executor.map, submit, as_completed and future.result (including ordering and error propagation).

**Your answer:**


## Q7. What is a race condition? Explain a read-modify-write lost update and why the GIL alone is not a general synchronization guarantee.

**Your answer:**


## Q8. Why must all threads use the same lock to protect shared state? What is a deadlock?

**Your answer:**


## Q9. Why must process pool workers be importable and serializable for spawn-based multiprocessing? Why is the if __name__ == '__main__' guard important?

**Your answer:**


## Q10. Define wall-clock latency, throughput and speedup. Why might a process pool be slower than sequential execution for small tasks or a CPU-limited host?

**Your answer:**
