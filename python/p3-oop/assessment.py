"""P3 starter: implement TODOs using README.md requirements."""
import json
from pathlib import Path

class Ticket:
    def __init__(self, ticket_id: str, description: str, priority: str):
        raise NotImplementedError

    @staticmethod
    def valid_id(ticket_id: str) -> bool:
        raise NotImplementedError

    @classmethod
    def from_dict(cls, record: dict):
        raise NotImplementedError

    @property
    def priority(self):
        raise NotImplementedError

    @priority.setter
    def priority(self, value):
        raise NotImplementedError

    @property
    def status(self):
        raise NotImplementedError

    @property
    def history(self):
        raise NotImplementedError

    def assign(self, engineer: str):
        raise NotImplementedError

    def start(self):
        raise NotImplementedError

    def escalate(self):
        raise NotImplementedError

    def resolve(self, resolution: str):
        raise NotImplementedError

    def close(self):
        raise NotImplementedError

    def reopen(self):
        raise NotImplementedError

    def recommended_team(self):
        raise NotImplementedError

    def __str__(self):
        raise NotImplementedError

    def __repr__(self):
        raise NotImplementedError

    def __eq__(self, other):
        raise NotImplementedError

class AccessTicket(Ticket):
    def recommended_team(self):
        raise NotImplementedError

class PaymentTicket(Ticket):
    def recommended_team(self):
        raise NotImplementedError

class ApplicationTicket(Ticket):
    def recommended_team(self):
        raise NotImplementedError

class TicketManager:
    def __init__(self):
        raise NotImplementedError

    def add(self, ticket: Ticket):
        raise NotImplementedError

    def get(self, ticket_id: str) -> Ticket:
        raise NotImplementedError

    def teams(self) -> dict[str, str]:
        raise NotImplementedError

def main():
    # TODO: load data, construct objects, demonstrate lifecycle and failures.
    raise NotImplementedError

if __name__ == "__main__":
    main()
