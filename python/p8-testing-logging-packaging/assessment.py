"""P8 manual verification guide. Complete shared package and test files first.
Run individual functions after the corresponding shared tasks.
"""

import subprocess
import sys

# Task 1 — Input validation (5 marks)
# Edit: src/support_triage/service.py
def verify_task_1():
    # from support_triage.domain import TicketRequest
    # from support_triage.service import validate_ticket
    # print(validate_ticket(TicketRequest("INC001", "  Check VPN.  ")))
    # TODO: demonstrate invalid ID and blank or non-string description.
    pass  # Remove after enabling or adding verification.


# Task 2 — Injectable classification service (6 marks)
# Edit: src/support_triage/service.py
def verify_task_2():
    # from support_triage.domain import TicketRequest
    # from support_triage.provider import mock_classify
    # from support_triage.service import TicketTriageService
    # service = TicketTriageService(mock_classify)
    # print(service.classify(TicketRequest("INC001", "  Check VPN.  ")))
    # TODO: substitute a different callable classifier and demonstrate an invalid result.
    pass  # Remove after enabling or adding verification.


# Task 3 — Safe application logging (6 marks)
# Edit: src/support_triage/service.py
def verify_task_3():
    # import logging
    # from support_triage.domain import TicketRequest
    # from support_triage.provider import mock_classify
    # from support_triage.service import TicketTriageService
    # logging.basicConfig(level=logging.INFO)
    # print(TicketTriageService(mock_classify).classify(TicketRequest("INC001", "Check VPN.")))
    # TODO: check warning and error events without exposing the input description.
    pass  # Remove after enabling or adding verification.


# Task 4 — Validation unit tests (5 marks)
# Edit: tests/test_validation.py
def verify_task_4():
    # import subprocess, sys
    # subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_validation.py", "-v"])
    # TODO: inspect each result and fix failing implementation or assertions.
    pass  # Remove after enabling or adding verification.


# Task 5 — Unit tests with mocks (8 marks)
# Edit: tests/test_service.py
def verify_task_5():
    # import subprocess, sys
    # subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_service.py", "-v"])
    # TODO: verify the mock call counts and exception assertions.
    pass  # Remove after enabling or adding verification.


# Task 6 — Logging tests (5 marks)
# Edit: tests/test_logging.py
def verify_task_6():
    # import subprocess, sys
    # subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_logging.py", "-v"])
    # TODO: verify level, event and data-minimization assertions.
    pass  # Remove after enabling or adding verification.


# Task 7 — Packaging and CLI smoke verification (5 marks)
# Edit: pyproject.toml, src/support_triage/cli.py, tests/test_cli.py
def verify_task_7():
    # import subprocess, sys
    # subprocess.run([sys.executable, "-m", "pip", "install", "-e", "."], check=True)
    # subprocess.run([sys.executable, "-m", "support_triage.cli", "data/tickets.json"], check=True)
    # subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])
    # TODO: run support-triage data/tickets.json in the activated terminal and compare JSON outputs.
    pass  # Remove after enabling or adding verification.


if __name__ == "__main__":
    # verify_task_1()
    # verify_task_2()
    # verify_task_3()
    # verify_task_4()
    # verify_task_5()
    # verify_task_6()
    # verify_task_7()
    pass
