import json
try:
    with open("tickets.json") as f:
        data = json.load(f)
except FileNotFoundError:
    print("Could not find tickets.json. Please check the file exists.")
    exit()

valid_tickets = []
for ticket in data:
    try:
        hours = ticket["hours_open"]
        valid_tickets.append(ticket)
    except KeyError:
        print(f"Skipping ticket {ticket['id']}: missing hours_open")
        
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

def find_crashes(tickets):
    crash_tickets = []
    
    for ticket in tickets:
        if "crash" in ticket["title"].lower():
            crash_tickets.append(ticket["id"])
            
    return crash_tickets

avg = average_hours(valid_tickets)
overdue_ids = overdue(valid_tickets)
by_priority = count_by_priority(valid_tickets)
crash_ids = find_crashes(valid_tickets)

summary = {
    "average_hours": avg,
    "overdue": overdue_ids,
    "by_priority": by_priority,
    "crashes": crash_ids,
}

with open("report.json","w") as f:
    json.dump(summary, f, indent=2)
    
with open("report.json") as f:
    loaded = json.load(f)
print(loaded)

print(f"Average hours open: {avg}")

print(f"Total Overdue valid_tickets are {overdue_ids}")

print(f"Total counts by priority {by_priority}")

print(f"Total tickets associated to crash are {crash_ids}")