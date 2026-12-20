"""Section C — Debugging and design repairs (20 marks).

Four independent exercises. Each is worth 5 marks.
Identify the problem (2 marks), then fix it (3 marks).
Run individual demonstration functions after fixing their code.
Keep your diagnosis next to each fix.
"""


# Exercise 1 — Shared registry (5 marks)
# Contract: each ExportRegistry must own its own entries.
# Problem to diagnose: registering in one registry affects another.
# Your diagnosis:
# TODO: correct the instance-state design.
class ExportRegistry:
    entries = {}

    def register(self, name, exporter):
        self.entries[name] = exporter


def demo_registry():
    a = ExportRegistry()
    b = ExportRegistry()
    a.register("csv", str)
    print("Should be empty:", b.entries)


# Exercise 2 — Hardwired dependency (5 marks)
# Contract: alert delivery can use any injected sender with send(message).
# Problem to diagnose: selecting a sender requires editing AlertService.
# Your diagnosis:
# TODO: change the service to receive its dependency and update the demo.
class EmailSender:
    def send(self, message):
        return f"EMAIL: {message}"


class SmsSender:
    def send(self, message):
        return f"SMS: {message}"


class AlertService:
    def __init__(self):
        self.sender = EmailSender()

    def alert(self, message):
        return self.sender.send(message)


def demo_alert():
    service = AlertService()
    print(service.alert("Incident assigned"))
    # TODO: demonstrate switching to SmsSender without changing AlertService.


# Exercise 3 — Broken substitution (5 marks)
# Contract: every TextFormatter.format_text returns a string.
# Problem to diagnose: the consumer fails with one implementation.
# Your diagnosis:
# TODO: repair the offending formatter while preserving the string contract.
class TextFormatter:
    def format_text(self, text: str) -> str:
        return text


class UpperFormatter(TextFormatter):
    def format_text(self, text: str):
        return {"text": text.upper()}


def add_heading(formatter: TextFormatter, value: str):
    return "RESULT: " + formatter.format_text(value)


def demo_formatter():
    print(add_heading(TextFormatter(), "hello"))
    print(add_heading(UpperFormatter(), "hello"))


# Exercise 4 — Accidental shared worker instances (5 marks)
# Contract: make_worker returns a new worker on every call.
# Problem to diagnose: separate callers unexpectedly share job state.
# Your diagnosis:
# TODO: repair creation while preserving the public make_worker function.
class ReportWorker:
    def __init__(self):
        self.jobs = []

    def enqueue(self, job):
        self.jobs.append(job)


_worker = ReportWorker()


def make_worker():
    return _worker


def demo_worker():
    first = make_worker()
    second = make_worker()
    first.enqueue("report-1")
    print("Should be empty:", second.jobs)


if __name__ == "__main__":
    # Uncomment and run one demonstration at a time after fixing it.
    # demo_registry()
    # demo_alert()
    # demo_formatter()
    # demo_worker()
    pass
