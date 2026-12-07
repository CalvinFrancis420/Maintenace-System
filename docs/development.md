# Developer guide

## Requirements

- Python 3.10 or newer.
- Tkinter/Tcl-Tk for the graphical example.
- No third-party Python packages are required for the examples.

## Run the examples

From the repository root:

```powershell
python -m examples.tkinter_demo
python -m examples.sqlite_demo
```

The SQLite example uses a temporary database and fictional records by default. Pass `--database path\to\example.db` if you want to keep a local copy for experimentation.

## Run the checks

```powershell
python -m compileall -q examples tests
python -m unittest discover -s tests -v
```

The automated tests cover reusable form validation and the sample database operations. The Tkinter window should be opened manually on a desktop with Tcl/Tk available; GUI display is not exercised in headless CI.

## Project layout

- `examples/form_validation.py` — small reusable validation helpers.
- `examples/tkinter_demo.py` — form, message-box, and Treeview patterns.
- `examples/sqlite_demo.py` — generic SQLite table and query example.
- `tests/` — standard-library tests.
- `docs/` — product and development guides.

