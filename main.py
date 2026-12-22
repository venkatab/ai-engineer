import json
from ticket_lib import load_tickets, average_hours, overdue, count_by_priority, find_crashes

if __name__ == "__main__":
    try:
        tickets = load_tickets("tickets.json")
    except FileNotFoundError:
        print("Could not find tickets.json. Please check the file exists.")
        exit()
        
    avg = average_hours(tickets)
    over_due = overdue(tickets)
    count_priority = count_by_priority(tickets)
    crash_ids = find_crashes(tickets)
    
    print(f"Avg hours open: {avg}")
    print(f"Overdue tickets: {over_due}")
    print(f"By priority: {count_priority}")
    print(f"Crash tickets: {crash_ids}")
    
    summary = {
        "average_hours": avg,
        "overdue": over_due,
        "by_priority": count_priority,
        "crashes": crash_ids,
    }

    with open("report.json","w") as f:
        json.dump(summary, f, indent=2)
    print("Report saved to report.json")
