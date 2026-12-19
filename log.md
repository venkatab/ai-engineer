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
