"""Section D — Practical assessment (40 marks). Complete each TODO."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Callable
import json

DATA_PATH = Path(__file__).resolve().parent / "data" / "requests.json"


@dataclass(frozen=True)
class ModelRequest:
    request_id: str
    priority: str
    prompt: str


@dataclass(frozen=True)
class ModelResponse:
    request_id: str
    provider: str
    text: str


class LegacyTextClient:
    """Supplied mock of an incompatible external SDK. Do not edit."""

    def complete(self, text: str) -> dict[str, str]:
        return {"answer": f"LEGACY: {text}"}


# Task 1 — Provider abstraction (4 marks)
# See README.md for full requirements.
class ModelProvider(ABC):
    # TODO: make generate an abstract method.
    def generate(self, prompt: str) -> str:
        raise NotImplementedError("TODO")


# Task 2 — Concrete mock providers (6 marks)
# See README.md for full requirements.
class FastProvider(ModelProvider):
    def generate(self, prompt: str) -> str:
        # TODO: implement the fast mock.
        raise NotImplementedError("TODO")


class QualityProvider(ModelProvider):
    def generate(self, prompt: str) -> str:
        # TODO: implement the quality mock.
        raise NotImplementedError("TODO")


# Task 3 — Legacy adapter (5 marks)
# See README.md for full requirements.
class LegacyProviderAdapter(ModelProvider):
    def __init__(self, client: LegacyTextClient):
        # TODO: retain the injected client.
        raise NotImplementedError("TODO")

    def generate(self, prompt: str) -> str:
        # TODO: translate the interface and return the client's answer.
        raise NotImplementedError("TODO")


# Task 4 — Registry-based provider factory (7 marks)
# See README.md for full requirements.
class ProviderFactory:
    def __init__(self):
        # TODO: initialize an instance-owned registry.
        raise NotImplementedError("TODO")

    def register(self, name: str, creator: Callable[[], ModelProvider]) -> None:
        # TODO: validate and register the constructor.
        raise NotImplementedError("TODO")

    def create(self, name: str) -> ModelProvider:
        # TODO: resolve and invoke the stored constructor.
        raise NotImplementedError("TODO")


# Task 5 — Selection strategies (6 marks)
# See README.md for full requirements.
class SelectionStrategy(ABC):
    # TODO: make select an abstract method.
    def select(self, request: ModelRequest) -> str:
        raise NotImplementedError("TODO")


class PriorityStrategy(SelectionStrategy):
    def select(self, request: ModelRequest) -> str:
        # TODO: select by priority.
        raise NotImplementedError("TODO")


class FixedProviderStrategy(SelectionStrategy):
    def __init__(self, provider_name: str):
        # TODO: validate and retain the configured name.
        raise NotImplementedError("TODO")

    def select(self, request: ModelRequest) -> str:
        # TODO: return the configured name regardless of priority.
        raise NotImplementedError("TODO")


# Task 6 — Model service with dependency injection (7 marks)
# See README.md for full requirements.
class ModelService:
    def __init__(self, factory: ProviderFactory, strategy: SelectionStrategy):
        # TODO: retain injected dependencies.
        raise NotImplementedError("TODO")

    def run(self, request: ModelRequest) -> ModelResponse:
        # TODO: validate, select, create, generate and wrap the response.
        raise NotImplementedError("TODO")


# Task 7 — End-to-end demonstration and extensibility (5 marks)
# See README.md for full requirements.
def main():
    # TODO: load the sample requests from DATA_PATH.
    # TODO: register the three initial provider constructors.
    # TODO: demonstrate priority-based and fixed-legacy routing.
    # TODO: register one new local provider without editing the existing service.
    # TODO: demonstrate one expected error.
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    main()
