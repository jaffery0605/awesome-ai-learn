from typing import TypedDict, NotRequired
from langgraph.graph import StateGraph, START, END


class TicketState(TypedDict):
    # TODO: Define required input fields and optional workflow fields.
    pass


def receive_ticket(state: TicketState) -> dict:
    """TODO: Read the ticket and return the received status."""
    raise NotImplementedError


def process_ticket(state: TicketState) -> dict:
    """TODO: Return processed status and the predefined resolution."""
    raise NotImplementedError


def finalize_ticket(state: TicketState) -> dict:
    """TODO: Read ticket details and resolution; return summary and completed status."""
    raise NotImplementedError


def build_graph():
    """TODO: Register three nodes, connect sequential edges, compile and return."""
    raise NotImplementedError


def main():
    initial_state = {
        "ticket_id": "INC002",
        "description": "Unable to access the payment dashboard",
    }
    # TODO: Build the graph, invoke it with initial_state and print the result.
    raise NotImplementedError


if __name__ == "__main__":
    main()
