# Maintenance System Desktop Portfolio

A public engineering portfolio for a Python desktop application project. This
repository demonstrates independent Tkinter components and a small SQLite
example with synthetic data. It does not contain the commercial application's
source code, production database, or installer.

> **Portfolio examples only.** The examples are educational and are not the
> complete Maintenance System product. No screenshots or executable are
> included in this initial local version.

## What this project demonstrates

- Python desktop UI composition with Tkinter and `ttk`.
- Form validation and clear user feedback.
- A sortable, tabular Treeview interface.
- Basic SQLite table creation, parameterized inserts, and ordered queries.
- Small, independently runnable examples with standard-library tests.

The examples use fictional equipment and site names. They do not connect to a
network service or reuse the source application's database schema.

## Run the examples

Requirements: Python 3.10 or newer. The Tkinter example also requires Tcl/Tk,
which is commonly included with Python distributions but may be a separate OS
package on Linux.

```powershell
python -m examples.tkinter_demo
python -m examples.sqlite_demo
python -m unittest discover -s tests -v
```

The SQLite example uses a temporary database and cleans it up by default. Pass
`--database path\to\demo.db` only if you want a persistent local example DB.

## Architecture

```mermaid
flowchart LR
    A[examples/tkinter_demo.py] --> B[Reusable Tkinter widgets]
    A --> C[examples/form_validation.py]
    D[examples/sqlite_demo.py] --> E[Python sqlite3]
    F[tests] --> C
    F --> E
```

The source application inspected during preparation has a separate
Tkinter/SQLite desktop architecture with optional LAN sync. Its schema and
sync implementation are not included here. See
[`docs/architecture.md`](docs/architecture.md) for the verified high-level
assessment and limits.

## Source project and boundaries

This portfolio was prepared from a separate source repository after a
read-only audit. Existing product code, business workflows, deployment
scripts, internal planning documents, installer binaries, and branding assets
were excluded. The examples were independently written with synthetic data.

The project owner states that the source project is entirely theirs. That is
an owner statement, not independent verification of employment, client,
commission, contributor, asset, or third-party rights. Details and open
reviews are recorded in [`docs/intellectual-property.md`](docs/intellectual-property.md).

## Licensing

Apache 2.0 applies only to marked files under `examples/`. Other repository
content, the complete commercial product, the SonKyk brand, and any future
executable are not licensed by that grant. See [`LICENSE`](LICENSE),
[`docs/licensing.md`](docs/licensing.md), and the contributor agreement draft.
The draft contribution policy has not been legally reviewed; external
contributions must not be merged until it is adopted.

## Documentation

- [Overview](docs/overview.md)
- [Verified features](docs/features.md)
- [Architecture assessment](docs/architecture.md)
- [Installation and use](docs/installation.md)
- [User guide](docs/user-guide.md)
- [Executable distribution status](docs/executable-distribution.md)
- [Development](docs/development.md)
- [Licensing](docs/licensing.md)
- [Intellectual property boundary](docs/intellectual-property.md)
- [Limitations](docs/limitations.md)
- [FAQ](docs/faq.md)
- [Audit and inclusion manifest](audit/)

## Contributing and professional engagement

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Contributions are welcome in
principle, subject to the rights review and signed contribution agreement
described there. For employment, collaboration, desktop automation, or
commercial enquiries, contact the project owner through an approved
professional channel. No personal contact details are published here.

