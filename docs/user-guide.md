# User guide

## Tkinter UI example

Run `python -m examples.tkinter_demo`. The window has two tabs.

1. On **Validated form**, review the sample title and ISO dates.
2. Select **Validate form** to see a confirmation dialog.
3. Clear the title or enter an invalid or reversed date range to see validation
   feedback.
4. Open **Table view** to inspect fictional equipment rows in a Treeview.

This demo keeps records in memory and does not save user entries.

## SQLite example

Run `python -m examples.sqlite_demo`. It creates a temporary database, inserts
two sample work orders with parameterized SQL, prints the ordered rows, and
cleans up the temporary directory. To retain a database for inspection, pass
`--database path\to\example.db`.

