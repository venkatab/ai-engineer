skills = ["HTML", "JavaScript", "Apex"]

print(skills[0])      # HTML (first item)
print(skills[-1])     # Apex (negative index counts from the end)
print(len(skills))    # 3 (like .length in JS, .size() in Apex)

skills.append("Python")   # like .push() / .add()
print(skills)             # ['HTML', 'JavaScript', 'Apex', 'Python']

print(skills[1:3])    # ['JavaScript', 'Apex'] (a "slice": from index 1 up to, not including, 3)

ticket = {"id": 101, "priority": "High", "hours_open": 30}

print(ticket["priority"])       # High
ticket["status"] = "Open"       # add a new key
print(ticket.get("owner"))      # None (safe lookup: no error if the key is missing)
print(ticket.get("owner", "Unassigned"))  # Unassigned (with a default value)

for skill in skills:
    print(f"I know {skill}")

for key, value in ticket.items():
    print(f"{key} = {value}")

for i in range(3):        # 0, 1, 2
    print(i)

for i, skill in enumerate(skills):   # when you need the index too
    print(i, skill)
    
hours = ticket["hours_open"]

if hours > 48:
    print("Overdue")
elif hours > 24:          # "elif", not "else if"
    print("At risk")
else:
    print("On track")

if ticket["priority"] == "High" and hours > 24:   # and / or / not, instead of && || !
    print("Escalate!")
    
def is_urgent(ticket):
    return ticket["priority"] == "High" and ticket["hours_open"] > 24

def greet(name, greeting="Hello"):    # default value, like JS
    return f"{greeting}, {name}!"

print(is_urgent(ticket))          # True
print(greet("Praveen"))           # Hello, Praveen!
print(greet("Praveen", "Hi"))     # Hi, Praveen!