
"""Unit tests for LEDGER SQLite connection management."""

import sqlite3
from pathlib import Path

import pytest

from ledger.infrastructure.database import connect_database


def test_database_enables_foreign_keys(tmp_path: Path) -> None:
    """Enable foreign key enforcement on every connection."""
    database_path = tmp_path / "ledger.sqlite3"

    connection = connect_database(database_path)

    try:
        result = connection.execute(
            "PRAGMA foreign_keys"
        ).fetchone()

        assert result is not None
        assert result[0] == 1
    finally:
        connection.close()


def test_database_rejects_invalid_path_type() -> None:
    """Reject database paths that are not Path objects."""
    with pytest.raises(
        TypeError,
        match="Database path must be a Path object",
    ):
        connect_database("ledger.sqlite3")


def test_database_rejects_memory_database() -> None:
    """Require a persistent database file path."""
    with pytest.raises(
        ValueError,
        match="Use a filesystem path for persistent databases",
    ):
        connect_database(Path(":memory:"))


def test_database_rejects_directory_path(tmp_path: Path) -> None:
    """Reject a directory as the database file."""
    with pytest.raises(
        ValueError,
        match="Database path must reference a file",
    ):
        connect_database(tmp_path)


def test_database_rejects_missing_parent_directory(
    tmp_path: Path,
) -> None:
    """Reject database paths with nonexistent parent directories."""
    database_path = tmp_path / "missing" / "ledger.sqlite3"

    with pytest.raises(
        FileNotFoundError,
        match="Database directory does not exist",
    ):
        connect_database(database_path)


def test_database_enforces_foreign_key_constraints(
    tmp_path: Path,
) -> None:
    """Reject rows referencing nonexistent parent records."""
    connection = connect_database(tmp_path / "ledger.sqlite3")

    try:
        connection.execute(
            "CREATE TABLE accounts (id INTEGER PRIMARY KEY)"
        )

        connection.execute(
            "CREATE TABLE entries ("
            "id INTEGER PRIMARY KEY, "
            "account_id INTEGER NOT NULL "
            "REFERENCES accounts(id)"
            ")"
        )

        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                "INSERT INTO entries (id, account_id) VALUES (?, ?)",
                (1, 999),
            )
    finally:
        connection.rollback()
        connection.close()


def test_database_commit_persists_data(tmp_path: Path) -> None:
    """Persist committed records across database connections."""
    database_path = tmp_path / "ledger.sqlite3"
    connection = connect_database(database_path)

    try:
        connection.execute(
            "CREATE TABLE test_records (id INTEGER PRIMARY KEY)"
        )
        connection.execute(
            "INSERT INTO test_records (id) VALUES (?)",
            (1,),
        )
        connection.commit()
    finally:
        connection.close()

    new_connection = connect_database(database_path)

    try:
        result = new_connection.execute(
            "SELECT id FROM test_records WHERE id = ?",
            (1,),
        ).fetchone()

        assert result == (1,)
    finally:
        new_connection.close()


def test_database_rollback_discards_uncommitted_data(
    tmp_path: Path,
) -> None:
    """Discard uncommitted changes when a transaction is rolled back."""
    database_path = tmp_path / "ledger.sqlite3"
    connection = connect_database(database_path)

    try:
        connection.execute(
            "CREATE TABLE test_records (id INTEGER PRIMARY KEY)"
        )
        connection.commit()

        connection.execute(
            "INSERT INTO test_records (id) VALUES (?)",
            (1,),
        )

        connection.rollback()

        result = connection.execute(
            "SELECT COUNT(*) FROM test_records"
        ).fetchone()

        assert result == (0,)
    finally:
        connection.close()
