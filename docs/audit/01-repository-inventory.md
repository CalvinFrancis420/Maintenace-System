# Source repository inventory

**Audited:** 7 December 2026, read-only. **Source:**
`Maintenance-System-Exe-Migration` under the parent Public Repo folder.

## Root structure

```text
Maintenance-System-Exe-Migration/
├── app/                 Python application, database, GUI, sync, CSV utility
├── docs/                Requirements, security, technical, cost, and rollout plans
├── $testDir/            Tracked IExpress-generated DDF artifact
├── *.md                 Product, build, install, deployment, developer guides
├── *.py                 Entry point, build helper, verification helper
├── *.bat, *.ps1, *.sh   Windows and Unix launch/build/install scripts
├── *.yml, Dockerfile    Docker configuration
├── *.spec               PyInstaller configuration
├── *.exe                24,424,706-byte Windows installer
├── *.ico                Application icon
├── requirements.txt     Pillow==10.0.0; PyInstaller==6.1.0
└── .git/                Existing shallow Git repository and origin remote
```

The working tree was clean. Git reported 52 tracked files. The only visible
commit is a shallow snapshot (`8e6e94be308f43035a4d1bb45c0833e8aeb8a384`),
authored by CalvinFrancis420. The source repository already has an `origin`
remote. This audit did not change it. No SQLite database, screenshot, or image
file was found in the source working tree; `icon.ico` is present.

## Significant components

- `app/main.py`: application setup, settings, main menus, sync startup.
- `app/gui/`: main notebook, calendar, client/site, job-card and settings UI.
- `app/database.py`: SQLite tables and CRUD/schema update logic.
- `app/sync_client.py`, `app/sync_server.py`: custom TCP/JSON synchronization
  prototype.
- `app/utils/csv_export.py`: product-shaped CSV exports.
- Build/install files and the installer EXE: packaging and Windows deployment.
- `docs/`: requirements, cost estimates, target cloud architecture, security
  findings, deployment plans, and technical descriptions.

## Git, ignored and untracked files

`git status --porcelain=v2 --untracked-files=all` was empty. The tracked
`.gitignore` excludes caches, build outputs, virtual environments, databases,
CSV exports, and logs. No untracked files were reported. The history is
shallow, so a complete contributor or secret-history review was not possible.

