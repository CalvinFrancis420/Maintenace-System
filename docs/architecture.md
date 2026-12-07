# Architecture assessment

## Source application: verified high-level flow

The inspected source is a Python/Tkinter desktop application. Its entry point
constructs `MainApplication`, initializes settings and a SQLite database,
sets up the main window, and adds calendar and job-card tabs. The client/site
page is opened in a separate top-level window. UI classes call methods on a
shared database object. Optional synchronization is started from the
application setup. CSV exports are provided by a utility module.

```mermaid
flowchart TD
    A[app/main.py] --> B[MainApplication]
    B --> C[MainWindow and Tkinter pages]
    B --> D[SQLite Database class]
    C --> D
    C --> E[CSV export utility]
    B -. optional LAN sync .-> F[SyncManager / SyncClient]
    F <--> G[SyncServer over TCP and JSON]
```

This diagram describes observed module relationships, not a security-approved
or production-ready architecture. UI and persistence are coupled through the
shared database object; a formal MVC, MVP, or MVVM separation was not found.

## Portfolio example architecture

```mermaid
flowchart LR
    A[examples/tkinter_demo.py] --> B[ttk notebook, form, Treeview]
    A --> C[examples/form_validation.py]
    D[examples/sqlite_demo.py] --> E[Python sqlite3]
    F[tests] --> C
```

The portfolio examples do not import the original source project and use
fictional records. They require only the Python standard library.

## Sync implementation status

The inspected server listens on TCP and supports ping/hash/push/pull actions.
The transport has no authentication or TLS. The push handler logs the request
and returns a success response without merging data. The pull handler returns
hash/timestamp metadata; it does not return database bytes. The client
therefore does not receive a database replacement in its pull path. Treat
sync as an incomplete prototype, not functional synchronization.

