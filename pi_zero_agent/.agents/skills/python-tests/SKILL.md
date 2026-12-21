---
name: python-tests
description: Write pytest tests for a Python file or function. Use when the user asks for tests.
---

# Python tests

1. Read the code to test with the read_file tool.
2. Write tests with pytest:
   - One test per behaviour: the normal case, edge cases and errors.
   - Names like `test_read_file_missing_returns_error`.
   - Do not call real APIs or the network; replace them with fakes.
3. Show the test file to the user and say where it should go (e.g. `tests/test_tools.py`).
4. Tell the user to run it with `python -m pytest`. Do not install packages yourself.
