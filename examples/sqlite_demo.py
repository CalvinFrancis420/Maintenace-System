# SPDX-License-Identifier: Apache-2.0
"""Create and query a tiny synthetic SQLite work-order dataset.

Run with: python -m examples.sqlite_demo
The default database is temporary and is removed when the command exits.
"""

from __future__ import annotations

import argparse
import sqlite3
import tempfile
from contextlib import contextmanager
from contextlib import closing
from pathlib import Path
from typing import Iterator


def initialize(connection: sqlite3.Connection) -> None:
    """Create a generic example table and seed a few fictional rows."""
    connection.execute(
        """CREATE TABLE IF NOT EXISTS work_orders (
               work_order_id INTEGER PRIMARY KEY,
               asset_name TEXT NOT NULL,
               scheduled_date TEXT NOT NULL,
               status TEXT NOT NULL CHECK (status IN ('Planned', 'Active', 'Complete'))
           )"""
    )
    connection.executemany(
        "INSERT INTO work_orders (asset_name, scheduled_date, status) VALUES (?, ?, ?)",
        (
            ("Sample pump", "2026-12-08", "Planned"),
            ("Sample panel", "2026-12-09", "Active"),
        ),
    )
    connection.commit()


def list_work_orders(connection: sqlite3.Connection) -> list[tuple[int, str, str, str]]:
    """Return work orders in date order."""
    return connection.execute(
        "SELECT work_order_id, asset_name, scheduled_date, status "
        "FROM work_orders ORDER BY scheduled_date, work_order_id"
    ).fetchall()


@contextmanager
def example_connection(database: Path | None = None) -> Iterator[sqlite3.Connection]:
    """Yield a connection, using an automatically cleaned temporary DB by default."""
    if database is not None:
        with closing(sqlite3.connect(database)) as connection:
            with connection:
                yield connection
        return

    with tempfile.TemporaryDirectory(prefix="maintenance-demo-") as folder:
        with closing(sqlite3.connect(Path(folder) / "example.db")) as connection:
            with connection:
                yield connection


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, help="Optional path for a persistent demo database")
    args = parser.parse_args()

    with example_connection(args.database) as connection:
        initialize(connection)
        for work_order in list_work_orders(connection):
            print(" | ".join(map(str, work_order)))


if __name__ == "__main__":
    main()

