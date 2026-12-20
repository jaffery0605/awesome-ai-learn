"""Supplied fixture and mock computation helpers. Do not modify."""
import hashlib
import json
from pathlib import Path


def load_records(path: str | Path) -> list[dict]:
    """Eager loader used to isolate the in-memory lookup experiment."""
    with Path(path).open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def load_queries(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def mock_fingerprint(model_version: str, text: str) -> str:
    """Deterministic repeatable CPU work; not an embedding or security primitive."""
    payload = json.dumps([model_version, text], ensure_ascii=False).encode("utf-8")
    digest = hashlib.sha256(payload).digest()
    for _ in range(400):
        digest = hashlib.sha256(digest).digest()
    return digest.hex()


def run_fingerprints(transform, requests: list[list[str]]) -> list[str]:
    return [transform(version, text) for version, text in requests]
