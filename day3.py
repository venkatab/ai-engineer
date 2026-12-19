text = "  Login page crashes on Safari  "

print(text.strip())          # "Login page crashes on Safari" (removes spaces at both ends)
print(text.lower())          # lowercase (like toLowerCase())
print(text.upper())          # uppercase
print("crash" in text)       # True (like .includes() in JS, .contains() in Apex)
print(text.strip().split(" "))   # ['Login', 'page', 'crashes', 'on', 'Safari'] (a list of words)
print(", ".join(["High", "Low"]))  # "High, Low" (joins a list into one string)
print(text.replace("Safari", "Chrome"))

# Write a file
with open("notes.txt", "w") as f:
    f.write("First line\n")
    f.write("Second line\n")

# Read the whole file
with open("notes.txt") as f:
    content = f.read()
print(content)

# Read line by line
with open("notes.txt") as f:
    for line in f:
        print(line.strip())
        
import json

ticket = {"id": 101, "priority": "High", "hours_open": 30}

# Python to JSON text
text = json.dumps(ticket)            # like JSON.stringify()
print(text)

# JSON text to Python
data = json.loads('{"id": 102, "priority": "Low"}')   # like JSON.parse()
print(data["priority"])

# Write and read JSON files
with open("ticket.json", "w") as f:
    json.dump(ticket, f, indent=2)   # indent=2 makes it readable

with open("ticket.json") as f:
    loaded = json.load(f)
print(loaded)

try:
    with open("missing.json") as f:
        data = json.load(f)
except FileNotFoundError:
    print("File not found, starting with an empty list")
    data = []

try:
    years = int("fourteen")
except ValueError as e:
    print(f"Not a number: {e}")