# Section A — Concepts (20 marks)

Each answer is worth 2 marks. Explain in your own words.

## Q1. What is a coroutine? When does calling an async def function execute its body, and what is the difference between a coroutine object and an asyncio Task?

**Your answer:**


## Q2. Explain the event loop and cooperative scheduling. Can an async def function still block the event loop?

**Your answer:**


## Q3. What is the difference between awaiting each coroutine in a loop and using asyncio.gather? Does gather guarantee completion order or result order?

**Your answer:**


## Q4. Compare asyncio.create_task, gather and TaskGroup. Why is structured concurrency useful when one child fails unexpectedly?

**Your answer:**


## Q5. What is an asyncio.Semaphore? Why is one shared semaphore needed, and how does it differ from a rate limiter?

**Your answer:**


## Q6. Compare a per-model-call timeout, a queue wait timeout and an end-to-end request deadline.

**Your answer:**


## Q7. What happens when task.cancel() is called? Why must a coroutine avoid swallowing CancelledError?

**Your answer:**


## Q8. Explain why cleanup in finally and async with matters during timeout or cancellation.

**Your answer:**


## Q9. What does asyncio.to_thread do? Why is it useful for blocking SDKs, and what happens when its awaiter is cancelled while the worker thread is already running?

**Your answer:**


## Q10. Compare asyncio, threading and multiprocessing for AI applications. Explain how peak in-flight requests, throughput, CPU and provider quotas influence your decision.

**Your answer:**
