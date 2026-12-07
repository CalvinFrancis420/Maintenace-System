# Architecture

The desktop application uses a straightforward Python structure: an application entry point initializes the user interface and local database, Tkinter pages provide maintenance workflows, and helper modules handle CSV exports and application paths.

```mermaid
flowchart TD
    A[Application startup] --> B[Tkinter desktop window]
    B --> C[Maintenance calendar]
    B --> D[Client and site management]
    B --> E[Job cards]
    C --> F[SQLite database]
    D --> F
    E --> F
    E --> G[CSV exports]
```

The standalone examples in this repository show a small version of these patterns without importing the complete application. The Tkinter example combines a validated form and table view. The SQLite example creates and queries a generic sample work-order table.

## Optional synchronization

An optional LAN sync prototype is present in the full application. It is experimental and incomplete. Its current transport does not provide authentication or encryption, and the data transfer handlers do not implement complete synchronization. Do not expose this feature to untrusted networks or rely on it for production data sharing.

