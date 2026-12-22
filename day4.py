from greetings import greet, PI      # import specific names
print(greet("Praveen"))
print(PI)

import greetings                     # or import the whole module
print(greetings.greet("Praveen"))

def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    # Runs only when you run this file directly: python greetings.py
    # Skipped when another file imports it
    print(greet("test"))
    
def average_hours(tickets: list[dict]) -> float:

def greet(name: str, excited: bool = False) -> str:
    
class Ticket:
    def __init__(self, id: int, priority: str, hours_open: int):
        self.id = id
        self.priority = priority
        self.hours_open = hours_open

    def is_overdue(self) -> bool:
        return self.hours_open > 48

t = Ticket(101, "High", 30)      # no "new" keyword
print(t.priority)                # High (dot access, unlike dict["key"])
print(t.is_overdue())            # False

from dataclasses import dataclass

@dataclass
class Ticket:
    id: int
    priority: str
    hours_open: int
    title: str = ""             # default value

    def is_overdue(self, threshold: int = 48) -> bool:
        return self.hours_open > threshold

t = Ticket(id=101, priority="High", hours_open=30, title="Login crash")
print(t)                 # Ticket(id=101, priority='High', hours_open=30, title='Login crash')
print(t.is_overdue())    # False