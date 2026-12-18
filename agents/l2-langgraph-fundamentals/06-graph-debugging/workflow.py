from typing import TypedDict, NotRequired, Annotated
import operator
import logging
from pathlib import Path
from langgraph.graph import StateGraph, START, END

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# TODO: Copy TicketState and the six workflow functions from Assignment 05.
# Add logging to the nodes and routing function.


def execute_with_invoke(graph, ticket):
    # TODO: Invoke the graph and print its final state.
    raise NotImplementedError


def execute_with_updates(graph, ticket):
    # TODO: Iterate over stream events in updates mode; print node names and updates.
    raise NotImplementedError


def execute_with_values(graph, ticket):
    # TODO: Iterate over stream events in values mode; print state snapshots.
    raise NotImplementedError


def visualize_graph(graph):
    # TODO: Print Mermaid source and save graph.mmd. PNG is optional.
    raise NotImplementedError


def demonstrate_failure(graph, ticket):
    # TODO: After temporarily introducing the failure, iterate over updates inside try/except and log the exception.
    raise NotImplementedError


def sample_ticket():
    return {
        "ticket_id": "INC011",
        "description": "Intermittent application outage",
        "health_checks": [False, False, True],
        "max_attempts": 3,
        "check_history": [],
        "activity_log": [],
    }


def main():
    # TODO: Build the reused graph and run each execution mode with sample_ticket().
    # TODO: Visualize the graph. Run failure and routing experiments separately.
    raise NotImplementedError


if __name__ == "__main__":
    main()
