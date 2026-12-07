# Classification and inclusion manifest

This records the proposal approved for local portfolio preparation. It is not
an approval to publish the repository or release an executable.

## Classification summary

- **PUBLIC:** No existing source file is copied directly. New independently
  authored files under `examples/` are scoped to Apache 2.0.
- **PRIVATE:** Existing app modules, database schema and workflows, sync code,
  deployment scripts, installer and internal business/technical planning
  documents.
- **REWRITE:** Generic Tkinter form, validation, Treeview, SQLite and
  architecture explanations; rewritten independently with synthetic data.
- **NEEDS-LEGAL-REVIEW:** Source ownership and contribution history, icon and
  installer rights, exact bundled licenses, agreement for assigning future
  contributions, brand/trademark use, and jurisdiction-specific license
  documents.

## Proposed destination contents

| Destination content | Source relationship | Decision |
|---|---|---|
| `examples/form_validation.py` | New implementation | Include; Apache 2.0 notice; synthetic/generic. |
| `examples/tkinter_demo.py` | Independent UI patterns | Include; Apache 2.0 notice; no product code or data. |
| `examples/sqlite_demo.py` | New generic data example | Include; Apache 2.0 notice; unrelated table and synthetic records. |
| README and `docs/*.md` | Rewritten from verified high-level audit facts | Include; no original document copied. |
| `docs/audit/*.md` | New audit record of observed source evidence | Include for owner review; source remains private. |
| Tests and GitHub Actions workflow | New checks over independent examples | Include; does not build private EXE. |
| `LICENSE`, `LICENSES/` | New scoped license notices | Apache applies only to marked files under `examples/`. |
| Existing app source, internal docs, build/install scripts, EXE and icon | Direct source materials | Exclude from this repository. |
| Screenshots | None in source checkout | None included in this initial version. |

## Approval record

The owner stated on 7 December 2026 that the project is entirely theirs and
approved this manifest for local preparation. This is recorded as an owner
statement; third-party, employment, client, commissioned, contributor, and
asset rights are not independently verified. Publication remains unauthorized.

