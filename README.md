# 🔧 Maintenance Management System

### A practical desktop tool for planning maintenance and tracking job cards

The Maintenance Management System is a Python desktop application for organizing clients, sites, planned maintenance, and service work. This repository is the project's public home for product information, user guidance, and selected standalone Python/Tkinter examples.

> **Windows installer:** An .exe file has been attached in this repository root directory for download and install.

## ✨ What the application helps you do

- Organize clients and their sites.
- Schedule maintenance by date and inspection category.
- Create and track job cards, including status, work notes, and resolution details.
- Export maintenance and job-card records to CSV for reporting.
- Keep application data in a local SQLite database.

## 🖼️ Screenshots


### Job cards

<img width="1913" height="1032" alt="image" src="https://github.com/user-attachments/assets/aa1f5a0b-ef03-4ccd-8f99-f4cb2fbd7062" />


### Maintenance calendar

<img width="1917" height="1031" alt="image" src="https://github.com/user-attachments/assets/bb9786d1-cb64-4614-9879-f7109877a115" />


## 🚀 Getting started

### Windows application

Download `MaintenanceSystemInstaller.exe` from the project page, run it, and follow the setup prompts. The application is designed for Windows desktop use; check the release notes for requirements for each build.

### Developer examples

The `examples/` directory contains independent Tkinter and SQLite examples. They run on Python 3.10 or newer and use only the standard library. Tkinter requires Tcl/Tk, which may need to be installed separately on Linux.

```powershell
python -m examples.tkinter_demo
python -m examples.sqlite_demo
python -m unittest discover -s tests -v
```

The examples use fictional records and do not access a customer database.

## 🧰 Technology

- **Python** for application logic.
- **Tkinter / ttk** for the Windows desktop interface.
- **SQLite** for local data storage.
- **CSV** for spreadsheet-friendly exports.
- **PyInstaller** for packaging the Windows application.

## 🗂️ Project contents

```text
Maintenace System/
├── examples/       Standalone Tkinter, validation, and SQLite examples
├── tests/          Standard-library tests
├── docs/           User, developer, architecture, and licensing guides
├── LICENSE         License scope for this repository
└── README.md       Project introduction and quick start
```

The complete application is distributed separately from these selected public examples. The examples are useful on their own and do not require the full application source.

## 📚 Documentation

- [Project overview](docs/overview.md)
- [Features](docs/features.md)
- [Architecture](docs/architecture.md)
- [Installation](docs/installation.md)
- [User guide](docs/user-guide.md)
- [Developer guide](docs/development.md)
- [Known limitations](docs/limitations.md)
- [Frequently asked questions](docs/faq.md)
- [Licensing](docs/licensing.md)
- [Contributing](CONTRIBUTING.md)

## 🔐 Data and network sync

Application records are stored locally in SQLite. Use your organization's normal backup and access-control practices for important data. The optional LAN synchronization code is experimental and incomplete; it does not provide the authentication, encryption, and complete data transfer needed for production use. Do not expose it to untrusted networks.

## 📄 License

The marked files under `examples/` are available under Apache License 2.0. The full Maintenance System product, the Windows installer, project branding, and other files are not included in that grant. See [LICENSE](LICENSE) and [the licensing guide](docs/licensing.md) for details.

## 🤝 Contributions and professional enquiries

I welcome questions, practical feedback, and development contributions. See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. For Python desktop development, maintenance workflow automation, integrations, or commercial enquiries, please contact me through the GitHub profile associated with this project.

