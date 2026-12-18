from typing import TypedDict, NotRequired
from langgraph.graph import StateGraph, START, END


class TicketState(TypedDict):
    # TODO: Define required and optional state fields from README.
    pass


def receive_ticket(state: TicketState) -> dict:
    """TODO: Set status to received."""
    raise NotImplementedError


def classify_ticket(state: TicketState) -> dict:
    """TODO: Match lowercase description against access, then payment keywords.
    Use general as the fallback. Return the category update.
    """
    raise NotImplementedError


def route_ticket(state: TicketState) -> str:
    """TODO: Return a routing label from state, not a state update."""
    raise NotImplementedError


def access_handler(state: TicketState) -> dict:
    """TODO: Return team, resolution and status specified in README."""
    raise NotImplementedError


def payment_handler(state: TicketState) -> dict:
    """TODO: Return team, resolution and status specified in README."""
    raise NotImplementedError


def general_handler(state: TicketState) -> dict:
    """TODO: Return team, resolution and status specified in README."""
    raise NotImplementedError


def finalize_ticket(state: TicketState) -> dict:
    """TODO: Format the summary and set status to completed."""
    raise NotImplementedError


def build_graph():
    """TODO: Register nodes, connect sequential and conditional edges,
    map routing labels to handlers, converge at finalize_ticket and compile.
    Do not register route_ticket as a separate node.
    """
    raise NotImplementedError


def main():
    tickets = [
        {"ticket_id": "INC003", "description": "Unable to login to my account"},
        {"ticket_id": "INC004", "description": "My payment transaction failed"},
        {"ticket_id": "INC005", "description": "The application is responding slowly"},
        {"ticket_id": "INC006", "description": "Unable to access the payment dashboard"},
    ]
    # TODO: Build the graph once, invoke it for each ticket and print results.
    raise NotImplementedError


if __name__ == "__main__":
    main()
