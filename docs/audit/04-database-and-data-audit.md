# Database and data audit

`app/database.py` creates five SQLite tables:

- `clients` — unique client name.
- `sites` — child of client, with site, location, SLA and equipment descriptors.
- `inspection_categories` — category lookup.
- `maintenance_records` — schedule dates, status and notes linked to site/category.
- `job_cards` — operational workflow fields linked to a site and optionally a
  maintenance record.

Foreign keys describe cascade behavior. Schema changes are applied with
`ALTER TABLE` checks. The module uses parameterized values for most CRUD
operations and also constructs update statements from field names. No
standalone migration set, indexes or triggers were found. Foreign key
enforcement is not explicitly enabled in the inspected connection setup.

The app's database may contain client/site and operational information, so
the live schema and all database files are excluded. No database file was
found in the source working tree. The portfolio's separate `sqlite_demo.py`
uses a synthetic `work_orders` table with fictional asset names.

