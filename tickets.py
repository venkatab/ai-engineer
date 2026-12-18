tickets = [
    {"id": 101, "priority": "High", "hours_open": 30},
    {"id": 102, "priority": "Low", "hours_open": 5},
    {"id": 103, "priority": "Medium", "hours_open": 52},
    {"id": 104, "priority": "High", "hours_open": 12},
    {"id": 105, "priority": "Low", "hours_open": 70},
]

def average_hours(tickets):
    
    total_hours = 0
    for ticket in tickets:
        total_hours = total_hours + ticket["hours_open"]
    avg_hours = total_hours/len(tickets)
    return avg_hours
    

def overdue(tickets):
    over_due_tickets = []
    for ticket in tickets:
        if ticket["hours_open"] > 48:
            over_due_tickets.append(ticket["id"])
    return over_due_tickets

          
def count_by_priority(tickets):
    counts = {}

    for ticket in tickets:
        priority = ticket["priority"]
        counts[priority] = counts.get(priority,0) + 1
    return counts


print(f"Average hours open: {average_hours(tickets)}")

print(f"Total Overdue tickets are {overdue(tickets)}")

print(f"Total counts by priority {count_by_priority(tickets)}")

