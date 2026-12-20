# P3 — Object-Oriented Programming

Build an in-memory support ticket lifecycle manager. Python 3.11+, standard library only. Allow 2–3 hours. Submit conceptual answers and output predictions in the Markdown files, fixes in debugging.py, and either assessment.py or assessment.ipynb. Do not submit both implementations. Run each debugging exercise independently. Explain your choices in review.

## Scoring
Concepts: 10 × 2 = 20; predictions: 5 × 4 = 20 (output and reasoning); debugging: 4 × 5 = 20 (cause and fix); practical: 40 as below. Partial credit for correct reasoning. No hardcoded sample answers.

## Practical tasks
1. **Ticket (7 marks):** constructor accepts ticket_id, description, priority; starts open, no assignee, no resolution. Validate IDs using static method: INC followed by exactly three ASCII digits. Reject blank descriptions. Use a priority property with setter accepting P1–P4 only. Expose status through a read-only property. Invalid values raise ValueError. No public status setter.
2. **Lifecycle (9 marks):** assign(nonblank engineer): open → assigned; start(): assigned → in_progress; escalate(): in_progress → escalated; resolve(nonblank resolution): in_progress or escalated → resolved; close(): resolved → closed; reopen(): closed → open, clearing assignee and resolution. Reject invalid transitions with ValueError without changing state. Record successful transitions as (old_status, new_status) tuples in an independent history list. Expose a copy of history.
3. **Alternative constructor (4 marks):** from_dict class method accepts ticket_id, description, priority; use cls so subclasses are preserved. Missing keys may raise KeyError. Ignore category here; manager chooses subclass externally.
4. **Inheritance (5 marks):** AccessTicket, PaymentTicket and ApplicationTicket inherit Ticket and override recommended_team() to return Access Management, Payment Operations and Application Support respectively. Base returns General Support. Do not duplicate constructor logic.
5. **Special methods (4 marks):** str(ticket) returns 'INC001 [P2] open' for the first sample initially. repr includes class name and identifier. Equality compares ticket IDs across Ticket subclasses; return NotImplemented for unrelated types. Do not implement hashing.
6. **Composition (7 marks):** TicketManager stores tickets by ID, rejects duplicates with ValueError, get raises KeyError for unknown IDs, teams returns mapping of ID to recommended team using polymorphism. Each manager owns its own dictionary.
7. **Demonstration (4 marks):** load sample JSON, instantiate appropriate subclasses via from_dict, register them, exercise valid and invalid transitions, show histories and teams. Use a path relative to the script or notebook assignment directory. No actual external actions.

## Expected demonstration
INC001: open → assigned → in_progress → escalated → resolved → closed → open. History contains six transitions; assignee and resolution are cleared on reopen. Closing INC002 while open raises ValueError and leaves its history empty. INC003 remains open. Teams: INC001 Access Management, INC002 Payment Operations, INC003 Application Support. Demonstrate independent histories, duplicate rejection, invalid priority, and subclass construction. No mandatory automated tests; reviewers may try additional inputs.

## Interview angle
Why protect state transitions? Why use composition for the manager rather than inheritance? What does Python name mangling actually guarantee? Why is a class method useful for alternate constructors?
