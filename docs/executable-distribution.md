# Executable distribution status

No executable is included or authorized for distribution in this portfolio.

The inspected source repository contains a 24,424,706-byte installer named
`MaintenanceSystemInstaller.exe`. The source PyInstaller spec builds an
application directory using `COLLECT`; a separate IExpress script packages
installer scripts and files from that build directory. The available installer
script requests administrator privileges and copies files to Program Files.

The installer was not run or rebuilt for this project. A clean Windows test,
code-signing review, bundled third-party software inventory, checksum
procedure, redistribution-rights review, and owner release approval remain
open. The standalone product source is not in this repository, so its EXE
cannot be built from this repository.

