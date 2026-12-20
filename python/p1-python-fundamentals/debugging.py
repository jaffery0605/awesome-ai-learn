"""Section C — Debugging (20 marks). Each challenge: 5 marks.
Explain the bug in a comment and fix it. Run each function separately.
"""

def remove_closed():
    # Expected: ["open", "open"]
    tickets = ["open", "closed", "closed", "open"]
    for ticket in tickets:
        if ticket == "closed":
            tickets.remove(ticket)
    return tickets


def count_categories():
    # Expected: {"access": 2, "payment": 1}
    counts = {}
    for category in ["access", "payment", "access"]:
        counts[category] += 1
    return counts


def independent_histories():
    # Expected: [["Ticket received"], [], []]
    histories = [[]] * 3
    histories[0].append("Ticket received")
    return histories


def sort_priorities():
    # Expected: [1, 2, 3, 4]; original priorities must remain unchanged.
    priorities = [3, 1, 4, 2]
    result = priorities.sort()
    return result
