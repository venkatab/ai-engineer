from dataclasses import dataclass
import json

@dataclass
class Ticket:
    id: int
    priority: str
    hours_open: int
    title: str
    
    def is_overdue(self, threshold: int = 48) -> bool:
        return self.hours_open > threshold
    
    def is_crash(self) -> bool:
        return "crash" in self.title.lower()
    
def load_tickets(path: str) -> list[Ticket]:
    tickets: list[Ticket] = []
    with open(path) as f:
        data = json.load(f)
        
    for d in data:
        try:
            tickets.append(Ticket(id=d["id"], priority=d["priority"], hours_open=d["hours_open"], title=d["title"]))
        except KeyError as e:
            print(f"Skipping ticket {d.get('id', 'unknown')}: missing {e}")
        
    return tickets
    
def average_hours(tickets: list[Ticket]) -> float:
    
    total_hours = 0
    for ticket in tickets:
        total_hours = total_hours + ticket.hours_open
    avg_hours = total_hours/len(tickets)
    return avg_hours
    

def overdue(tickets: list[Ticket]) -> list[int]:
    over_due_tickets = []
    for ticket in tickets:
        if ticket.is_overdue():
            over_due_tickets.append(ticket.id)
    return over_due_tickets

          
def count_by_priority(tickets: list[Ticket]) -> dict[str, int]:
    counts = {}

    for ticket in tickets:
        priority = ticket.priority
        counts[priority] = counts.get(priority,0) + 1
    return counts

def find_crashes(tickets: list[Ticket]) -> list[int]:
    crash_tickets = []
    
    for ticket in tickets:
        if ticket.is_crash():
            crash_tickets.append(ticket.id)
            
    return crash_tickets
    
if __name__ == "__main__":
    for t in load_tickets("tickets.json"):
        print(t)