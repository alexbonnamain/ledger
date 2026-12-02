
"""SQLite connection management for the LEDGER application."""

import sqlite3
from pathlib import Path


def connect_database(database_path: Path) -> sqlite3.Connection:
    """Create a SQLite connection with integrity safeguards."""
    if not isinstance(database_path, Path):
        raise TypeError("Database path must be a Path object.")

    if database_path == Path(":memory:"):
        raise ValueError("Use a filesystem path for persistent databases.")

    database_path = database_path.expanduser().resolve()

    if database_path.exists() and not database_path.is_file():
        raise ValueError("Database path must reference a file.")

    if not database_path.parent.is_dir():
        raise FileNotFoundError("Database directory does not exist.")

    # Start in SQLite autocommit mode to configure the connection.
    connection = sqlite3.connect(
        database_path,
        timeout=10.0,
        autocommit=True,
    )

    try:
        # Foreign keys must be enabled outside an active transaction.
        connection.execute("PRAGMA foreign_keys = ON")

        foreign_keys_enabled = connection.execute(
            "PRAGMA foreign_keys"
        ).fetchone()[0]

        if foreign_keys_enabled != 1:
            raise RuntimeError(
                "SQLite foreign keys could not be enabled."
            )

        # Enable Python-managed transactions after configuring SQLite.
        connection.autocommit = False

        return connection

    except Exception:
        connection.close()
        raise