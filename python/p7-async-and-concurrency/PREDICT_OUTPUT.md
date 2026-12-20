# Section B — Predict the output (20 marks)

Predict without executing first. Each question is worth 4 marks: 2 for output, 2 for reasoning. Run each snippet in its own script (not inside an already-running notebook event loop) to verify.

## Q1. Coroutine creation vs execution

```python
import asyncio

async def work():
    print("inside")
    return 7

async def main():
    coroutine = work()
    print("created")
    print(await coroutine)

asyncio.run(main())
```

**Predicted output:**

**Reasoning:**

## Q2. Gather result ordering

```python
import asyncio

async def work(value, delay):
    await asyncio.sleep(delay)
    return value

async def main():
    result = await asyncio.gather(work("A", 0.03), work("B", 0))
    print(result)

asyncio.run(main())
```

**Predicted output:**

**Reasoning:**

## Q3. Semaphore and peak occupancy

```python
import asyncio

async def main():
    sem = asyncio.Semaphore(1)
    active = 0
    peak = 0

    async def work():
        nonlocal active, peak
        async with sem:
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0)
            active -= 1

    await asyncio.gather(work(), work(), work())
    print(peak, active)

asyncio.run(main())
```

**Predicted output:**

**Reasoning:**

## Q4. Timeout cleanup

```python
import asyncio

async def slow():
    try:
        await asyncio.sleep(10)
    finally:
        print("cleanup")

async def main():
    try:
        await asyncio.wait_for(slow(), timeout=0.05)
    except TimeoutError:
        print("timeout")

asyncio.run(main())
```

**Predicted output:**

**Reasoning:**

## Q5. Cancellation at a controlled await point

```python
import asyncio

async def main():
    started = asyncio.Event()

    async def worker():
        print("started")
        started.set()
        try:
            await asyncio.sleep(10)
        finally:
            print("released")

    task = asyncio.create_task(worker())
    await started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("cancelled")
    print(task.cancelled())

asyncio.run(main())
```

**Predicted output:**

**Reasoning:**
