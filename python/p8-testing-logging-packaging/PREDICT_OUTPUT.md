# Section B — Predict the output (20 marks)

Predict before executing. Each question is worth 4 marks: 2 output and 2 reasoning. Run independent snippets to verify.

## Q1. AssertRaises checks expected failures

```python
import unittest

case = unittest.TestCase()
with case.assertRaises(ValueError):
    int("invalid")
print("checked")
```

**Predicted output:**

**Reasoning:**

## Q2. Mock return value and call count

```python
from unittest.mock import Mock

classifier = Mock(return_value="access")
print(classifier("VPN"))
print(classifier.call_count)
print(classifier.call_args.args)
```

**Predicted output:**

**Reasoning:**

## Q3. Mock side effect

```python
from unittest.mock import Mock

provider = Mock(side_effect=[RuntimeError("temporary"), "ok"])
try:
    provider()
except RuntimeError:
    print("failed")
print(provider())
print(provider.call_count)
```

**Predicted output:**

**Reasoning:**

## Q4. Logging level filtering

```python
import logging
import sys

logger = logging.getLogger("prediction")
logger.handlers.clear()
logger.propagate = False
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter("%(levelname)s:%(message)s"))
logger.addHandler(handler)
logger.setLevel(logging.WARNING)
logger.info("ready")
logger.warning("slow")
logger.error("failed")
```

**Predicted output:**

**Reasoning:**

## Q5. Import-style entry guard

```python
def entry(name):
    if name == "__main__":
        print("executed")
    else:
        print("imported")

entry("support_triage.cli")
entry("__main__")
```

**Predicted output:**

**Reasoning:**
