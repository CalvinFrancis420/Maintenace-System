# Development

## Layout

- `examples/form_validation.py`: pure validation helpers.
- `examples/tkinter_demo.py`: runnable Tkinter form and Treeview gallery.
- `examples/sqlite_demo.py`: generic SQLite table and query example.
- `tests/`: standard-library unit tests.
- `audit/`: read-only source assessment and inclusion decisions.

## Checks

```powershell
python -m compileall -q examples tests
python -m unittest discover -s tests -v
```

The test suite exercises pure validation and SQLite behavior. GUI creation is
not automated in headless CI; launch the Tkinter example manually on a desktop
with Tcl/Tk installed.

## Dependencies

The examples use the Python standard library only. The root source project's
Pillow and PyInstaller requirements are not carried into this repository.

