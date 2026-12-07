# Interviewer card: Round 3

[exhibits/exhibit_c_tickets.py](../exhibits/exhibit_c_tickets.py) · **Only open this if you're a panelist for Round 3.**

## Panelist 1: Concepts

| Card | Listen for |
|---|---|
| What does `super().__init__()` do in a subclass? | **Say it:** it runs the parent class's `__init__`, so the parent's attributes get set on this object too. **Show it:** a subclass they wrote. (Exhibit C's subclasses don't define `__init__`, so they inherit the parent's automatically.) **Why it:** without it, a subclass that defines its own `__init__` is missing the parent's attributes and crashes with an `AttributeError` later. |
| What is polymorphism? | **Say it:** different classes answer the same method call in their own way. **Show it:** `ticket.price()` on line 19 gives a different answer for each ticket type. **Why it:** the loop doesn't need `if`/`isinstance` checks; adding a new ticket type means adding a class, not editing the loop. |

**Concept hint (after two stalls):** "I'm giving you a hint: whose `__init__` does `super()` point to?" / "I'm giving you a hint: what does line 19 call for each ticket?"

## Panelist 2: Code, Exhibit C

| Question | A strong answer |
|---|---|
| What does this code do, and do you see a bug? | Adds up the price of three kinds of tickets. Bug: `StudentTicket` defines `get_price`, not `price`, so it doesn't override anything. |
| Predict exactly what it prints. | **`170`**, with no error. 40 + 90 + 40. The intended total is 150 (40 + 90 + 20). |
| Which line causes the problem? | Line 13: the method is named `get_price`, so line 19 runs the inherited `Ticket.price` and charges the full 40. |
| How would you fix it? | Rename `get_price` to `price` on line 13. |
| What test would prove your fix works? | `StudentTicket(40).price() == 20`, and the total is `150`. |

## Hints (only after two stalls)

1. "I'm giving you a hint: which `price` method runs for the student ticket?"
2. "I'm giving you a hint: compare the method names in each class."

## Check

`python3 exhibit_c_tickets.py` prints `170`.
