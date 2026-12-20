"""Public contract. Choose the internal design and add modules as needed."""
from pathlib import Path


async def process(path: Path, classifier, catalogue, *, limit: int = 2,
                  timeout: float = 0.25, attempts: int = 2) -> list[dict]:
    """Return one outcome per nonblank line in input order."""
    # TODO: implement the seven milestones described in README.md.
    raise NotImplementedError("Complete the capstone")
