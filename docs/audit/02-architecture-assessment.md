# Architecture assessment

The application starts at `app/main.py`. `MainApplication` creates a shared
SQLite `Database`, loads JSON settings, initializes optional sync, constructs
`MainWindow`, and registers calendar and job-card pages. Client/site
management is shown in a top-level window. UI pages call database methods
directly. The database also mirrors a copy into the application directory.
CSV export is implemented by a separate helper module.

Observed flow:

```mermaid
flowchart TD
    A[main.py] --> B[MainApplication]
    B --> C[Tkinter MainWindow and pages]
    C --> D[Database class / SQLite]
    C --> E[CSVExporter]
    B -. optional .-> F[SyncManager / SyncClient]
    F <--> G[SyncServer TCP JSON]
```

The code is a small desktop application with direct UI-to-database coupling;
no conventional MVC/MVP/MVVM boundary was identified. Settings are JSON and
paths are selected by `app_paths.py`. The sync modules use background threads.
No Docker requirement exists in the Python code; Docker files attempt to run a
GUI container and require display forwarding.

## Verified sync limitations

`SyncServer` binds to `0.0.0.0` by default when started, accepts TCP clients,
and has no authentication or TLS. It uses MD5 to compare database files.
`_handle_push` only logs and acknowledges requests; `_handle_pull` returns a
hash and timestamp rather than the database content. `SyncClient.pull_database`
does not write returned database bytes. Consequently, the code does not
implement the full database synchronization described by some source guides.

The architecture is documented for audit context only; the source modules
are not included in the portfolio repository.

