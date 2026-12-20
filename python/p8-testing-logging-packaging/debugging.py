"""Section C — Debugging (20 marks). Diagnosis 2 + repair 3 each.
Four independent test/maintenance problems. Run a single demo at a time.
"""
import logging
import unittest
from unittest.mock import Mock


# Exercise 1 — Weak assertion.
# Contract: price returns quantity * unit_cost.
# Diagnosis:
# TODO: fix the assertion so it compares actual and expected values.
# Demonstrate that the corrected test catches the implementation defect.
# Then repair the implementation.
def price(quantity, unit_cost):
    return quantity + unit_cost


def demo_price():
    case = unittest.TestCase()
    result = price(3, 5)
    case.assertTrue("expected 15")
    print("claimed pass:", result)


# Exercise 2 — Shared fixture between tests.
# Contract: each test starts with an empty list.
# Diagnosis:
# TODO: move initialization into an appropriate per-test fixture.
class QueueTests(unittest.TestCase):
    items = []

    def test_a_add(self):
        self.assertEqual(self.items, [])
        self.items.append("ticket")

    def test_b_empty(self):
        self.assertEqual(self.items, [])


def demo_fixture():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(QueueTests)
    unittest.TextTestRunner(verbosity=2).run(suite)


# Exercise 3 — Mock not actually verified.
# Contract: send_summary must call the supplied sender once, with "summary".
# Diagnosis:
# TODO: repair the behaviour and verify the exact mock call.
def send_summary(sender):
    return "sent"


def demo_mock():
    sender = Mock(return_value=None)
    result = send_summary(sender)
    unittest.TestCase().assertEqual(result, "sent")
    # TODO: add the missing mock assertion.


# Exercise 4 — Sensitive application content in logs.
# Contract: log only the validated synthetic case ID, not the private message.
# Diagnosis:
# TODO: use a parameterized, safe log event; verify no raw message appears.
logger = logging.getLogger("debugging.demo")

def report_case(case_id, private_message):
    logger.info("case=%s description=%s", case_id, private_message)


def demo_logging():
    logging.basicConfig(level=logging.INFO)
    report_case("INC007", "SYNTHETIC_PRIVATE_DESCRIPTION")


if __name__ == "__main__":
    # demo_price()
    # demo_fixture()
    # demo_mock()
    # demo_logging()
    pass
