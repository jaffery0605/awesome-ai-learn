# Four independent debugging challenges (5 marks each).
# Fix each and explain the cause. Run one function at a time.
def challenge_1():
    # Each object should own a separate history.
    class Ticket:
        def __init__(self, history=[]):
            self.history = history
    a, b = Ticket(), Ticket()
    a.history.append("open")
    assert b.history == []

def challenge_2():
    # Priority setter should store a valid value without recursion.
    class Ticket:
        @property
        def priority(self):
            return self._priority
        @priority.setter
        def priority(self, value):
            if value not in {"P1", "P2", "P3", "P4"}:
                raise ValueError(value)
            self.priority = value
    t = Ticket()
    t.priority = "P2"
    assert t.priority == "P2"

def challenge_3():
    # Child must initialize inherited identifier.
    class Ticket:
        def __init__(self, ticket_id):
            self.ticket_id = ticket_id
    class PaymentTicket(Ticket):
        def __init__(self, ticket_id):
            self.team = "Payment"
    assert PaymentTicket("INC001").ticket_id == "INC001"

def challenge_4():
    # Alternate constructor must preserve subclass type.
    class Ticket:
        @classmethod
        def create(cls):
            return Ticket()
    class AccessTicket(Ticket):
        pass
    assert isinstance(AccessTicket.create(), AccessTicket)
