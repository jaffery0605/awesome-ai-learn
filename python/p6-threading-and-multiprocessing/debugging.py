"""Section C — Debugging (20 marks). Each exercise: diagnosis 2, fix 3.
Run one demonstration at a time. Keep your diagnosis next to each repair.
"""
import threading
import time
from concurrent.futures import ThreadPoolExecutor


# Exercise 1 — Callback called on the wrong thread.
# Contract: work must execute inside the new worker thread.
# Diagnosis:
# TODO: repair the target argument.
def identify_thread():
    print(threading.current_thread().name)


def demo_target():
    thread = threading.Thread(target=identify_thread(), name="worker")
    thread.start()
    thread.join()


# Exercise 2 — Reading a result before the worker finishes.
# Contract: display the completed output after the worker finishes.
# Diagnosis:
# TODO: synchronize before returning the value.
def demo_completion():
    result = []

    def produce():
        time.sleep(0.05)
        result.append("complete")

    thread = threading.Thread(target=produce)
    thread.start()
    print(result)  # May be empty; must reliably contain "complete".
    thread.join()


# Exercise 3 — Incorrect lock scope.
# Contract: two workers each increment the same counter five times.
# Diagnosis:
# TODO: ensure both workers use one shared lock for read-modify-write.
def demo_lock():
    counter = 0

    def update():
        nonlocal counter
        local_lock = threading.Lock()
        for _ in range(5):
            with local_lock:
                previous = counter
                time.sleep(0.001)
                counter = previous + 1

    a = threading.Thread(target=update)
    b = threading.Thread(target=update)
    a.start()
    b.start()
    a.join()
    b.join()
    print(counter)  # Must reliably be 10; buggy result may vary.


# Exercise 4 — Ignored worker failure.
# Contract: observe the exception raised by the submitted task,
# and print its error message instead of reporting success.
# Diagnosis:
# TODO: collect the Future result and handle the known ValueError.
def failing_job():
    raise ValueError("invalid request")


def demo_future():
    with ThreadPoolExecutor(max_workers=1) as pool:
        pool.submit(failing_job)
    print("success")


if __name__ == "__main__":
    # Uncomment one demonstration at a time after fixing it.
    # demo_target()
    # demo_completion()
    # demo_lock()
    # demo_future()
    pass
