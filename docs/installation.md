# Installation

## Windows application

The Windows installer download will be added to the project page when a build is ready to share. When available:

1. Download `MaintenanceSystemInstaller.exe` from the project page.
2. Run the installer and follow its prompts.
3. Launch Maintenance System from the shortcut created during installation.
4. On first use, create client and site records before scheduling work.

Check the release notes for the supported Windows version and build-specific requirements. No installer is included in this version of the repository.

## Python examples

The examples require Python 3.10 or newer. The GUI example also needs Tkinter and Tcl/Tk. From the repository root:

```powershell
python -m examples.tkinter_demo
python -m examples.sqlite_demo
```

