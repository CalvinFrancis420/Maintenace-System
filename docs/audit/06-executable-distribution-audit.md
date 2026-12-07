# Executable distribution audit

The source `maintenance_system.spec` analyzes `app/main.py`, names the program
`MaintenanceSystem`, includes `icon.ico`, and ends with a PyInstaller
`COLLECT` step, which describes a directory-style bundle. The source lists
Python 3.8+ in guides and Python 3.11-slim in its Dockerfile; the actual build
Python version is not recorded in the inspected checkout.

`build_iexpress.ps1` expects `dist/MaintenanceSystem`, collects that directory
plus installer scripts, and asks IExpress to create
`MaintenanceSystemInstaller.exe`. `installer.nsi` is an alternative NSIS
installer recipe. The existing installer file is 24,424,706 bytes and carries
version metadata 1.0.0.0. No executable was rebuilt or run during this audit.

The exact bundled Python, Tcl/Tk, SQLite and third-party versions, signatures,
hashes, installation behavior on a clean machine, and redistribution rights
remain unverified. The binary and build scripts are excluded from this
portfolio.

