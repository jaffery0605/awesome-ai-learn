from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class TicketState(TypedDict):
    # TODO: Define ticket_id, description and status as strings.
    pass


def process_ticket(state: TicketState) -> dict:
    """TODO: Return the state update that marks the ticket as processed."""
    raise NotImplementedError


def build_graph():
    """TODO: Initialize StateGraph, register the node, connect edges and compile."""
    raise NotImplementedError


def main():
    initial_state = {
        "ticket_id": "INC001",
        "description": "Unable to access the application",
        "status": "received",
    }
    # TODO: Build the graph, invoke it with initial_state and print the final state.
    raise NotImplementedError


if __name__ == "__main__":
    main()
