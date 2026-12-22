# Learning Log

## Week 1, Day 1 (Dec 16, 2026)

**Learned:**

- A virtual environment (.venv) is a private Python for each project, like node_modules
- Activate it with `source .venv/bin/activate`; the prompt then shows (.venv)
- Run files with `python hello.py`, not just `hello.py`
- input() reads text from the user; print() outputs text
- f-strings put values into text: f"Hello, {name}"

**Confused by:**

- Nothing Today

**Question for next time:**

- (one thing you're curious about)

## Week 1, Day 2 (Dec 18, 2026)

**Learned:**

- Python doesn't have any variable declarations, we can just assign a value and it's considered as declared // no total_value; do it as total_value = 0
- Python ignores semi colons ;
- total["Key"] - reading value from object if the key is not available it throws an error
- For optional keys we can do total.get("Key",0) if the key is not available, python will return None, same as Null. It defaults to 0 as value if we provide after comma.
- elif can't come after else
- Start results inside the function and return them; nothing comes back without return.

**Confused by:**

- Nothing Today

**Question for next time:**

- how do I read data from a file?

## Week 1, Day 3 (Dec 18, 2026)

**Learned:**

- we use colon(:) in every place where a new block starts
- use dumps/loads for string and dump/load for files
- json.dumps is similar to json.stringify / json.loads is similar to json.parse
- to use files use with open("file name","w/a") as f:
- w when to write and a to append
- use try and except as try/catch block
- f ticket["hours_open"]: checks whether the value is truthy, not whether the key exists. 0 counts as false, so valid data gets skipped.
- A function should only use its own parameters, not variables from outside it.
- Catch specific errors (KeyError, FileNotFoundError), never a bare except:

**Confused by:**

- Nothing Today

**Question for next time:**

- How do I split my code across multiple files?

## Week 1, Day 4 (Dec 20, 2026)

**Learned:**

- Mostly right; sharpen the wording. Both functions convert a Python object (a dictionary or list) into JSON text. The difference is where the text goes:

json.dumps(data) returns it as a string
json.dump(data, f) writes it to a file

"Converts a JSON to string" isn't quite right: the input is a Python dictionary or list, and the output is JSON. The load/loads pair goes the other way, from JSON text back to Python.

- why use with to open the file?
  with closes the file automatically when the block ends, even if an error happens inside it. Without it, you'd have to call f.close() yourself, and if something crashed before that line, the file would be left open and your written data might not be saved. It's a built-in try/finally.

- We can use from filename import a.,b,c to only import parts of the other file
- use import filename to import entire file
- use if **name** == "**main**": to run any code only if the execution context is that file, this will exclude any code inthis block to be executed when imported.
- Python will assign the name as main for thefile it's running and module name for any that are imported
- dataclasses are used when we use any class specifically for data setup purpose, it will automatically write the constructor for us i.e init
- use . syntax to read from class/object type and [] to read from dictionary
- use type hints they are not required but let your IDE warn about the syntax error. Type hints tell us about the data type that's going into a varaibale or what the function might return

- **Confused by:**

- Nothing Today

**Question for next time:**

-
