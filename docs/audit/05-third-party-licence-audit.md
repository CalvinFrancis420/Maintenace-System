# Third-party dependency and license audit

| Package/component | Version / evidence | Purpose | Distribution and license status | Action |
|---|---|---|---|---|
| Pillow | `Pillow==10.0.0` in requirements | Referenced by verification helper only; application modules do not import it | Upstream release identifies MIT-CMU; inclusion in installer not verified | Exclude from portfolio; not needed by examples. |
| PyInstaller | `PyInstaller==6.1.0` in requirements and spec/build scripts | Package the application into a directory bundle | v6.1.0 docs describe GPL licensing with exception for bundling commercial applications; actual installer payload was not inventoried | Exclude tooling from portfolio; review bundle contents before any EXE release. |
| Python standard library | Tkinter, sqlite3, socket, json, etc. | Application/runtime implementation | Python/runtime and Tcl/Tk redistribution details depend on build environment and bundle; no bundle audit done | No need for public example dependencies. |
| `icon.ico` | Source asset, no provenance record found | Application branding/icon | License/ownership unknown | Exclude pending rights review. |
| Installer EXE | 24,424,706 bytes; version 1.0.0.0 metadata | Windows installer | Bundled payload and all component notices were not extracted or inspected | Exclude; no redistribution approval. |

The source application examples require no third-party Python dependency. The
portfolio uses only Python's standard library. License findings are based on
the pinned requirement declarations and upstream license records; they do not
constitute legal advice or prove binary redistribution compliance.

Upstream references: [Pillow 10.0.0 on PyPI](https://pypi.org/project/pillow/10.0.0/)
and [PyInstaller 6.1.0 license documentation](https://pyinstaller.org/en/v6.1.0/license.html).

