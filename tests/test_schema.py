
"""Tests for the LEDGER SQLite database schema."""

import sqlite3
from pathlib import Path
from uuid import uuid4

import pytest

from ledger.infrastructure.database import connect_database
from ledger.infrastructure.schema import create_schema


@pytest.fixture
def database(tmp_path: Path):
    """Create an isolated temporary database for each test."""
    connection = connect_database(tmp_path / "ledger_test.sqlite3")
    create_schema(connection)

    try:
        yield connection
    finally:
        connection.rollback()
        connection.close()


def test_schema_creates_required_tables(database) -> None:
    """Verify that all accounting tables exist."""
    rows = database.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
        """
    ).fetchall()

    assert [row[0] for row in rows] == [
        "accounts",
        "journal_entries",
        "journal_transactions",
    ]


def test_schema_accepts_valid_account(database) -> None:
    """Allow valid accounting account records."""
    account_id = str(uuid4())

    database.execute(
        "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
        (account_id, "Cash", "asset"),
    )

    row = database.execute(
        "SELECT name, type FROM accounts WHERE id = ?",
        (account_id,),
    ).fetchone()

    assert row == ("Cash", "asset")


@pytest.mark.parametrize("name", ["", " ", "   "])
def test_schema_rejects_empty_account_names(database, name) -> None:
    """Reject empty or whitespace-only account names."""
    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
            (str(uuid4()), name, "asset"),
        )


def test_schema_rejects_invalid_account_type(database) -> None:
    """Reject unsupported accounting classifications."""
    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
            (str(uuid4()), "Cash", "invalid"),
        )


@pytest.mark.parametrize("amount", [0, -1, -5000])
def test_schema_rejects_non_positive_amounts(
    database,
    amount: int,
) -> None:
    """Reject accounting entry amounts that are not positive."""
    account_id = str(uuid4())
    transaction_id = str(uuid4())

    database.execute(
        "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
        (account_id, "Cash", "asset"),
    )

    database.execute(
        "INSERT INTO journal_transactions (id) VALUES (?)",
        (transaction_id,),
    )

    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            """
            INSERT INTO journal_entries (
                transaction_id,
                account_id,
                amount_cents,
                entry_type
            )
            VALUES (?, ?, ?, ?)
            """,
            (transaction_id, account_id, amount, "debit"),
        )


def test_schema_rejects_invalid_entry_type(database) -> None:
    """Reject unsupported debit and credit classifications."""
    account_id = str(uuid4())
    transaction_id = str(uuid4())

    database.execute(
        "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
        (account_id, "Cash", "asset"),
    )

    database.execute(
        "INSERT INTO journal_transactions (id) VALUES (?)",
        (transaction_id,),
    )

    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            """
            INSERT INTO journal_entries (
                transaction_id,
                account_id,
                amount_cents,
                entry_type
            )
            VALUES (?, ?, ?, ?)
            """,
            (transaction_id, account_id, 10000, "invalid"),
        )


def test_schema_rejects_missing_account_reference(database) -> None:
    """Reject entries associated with nonexistent accounts."""
    transaction_id = str(uuid4())

    database.execute(
        "INSERT INTO journal_transactions (id) VALUES (?)",
        (transaction_id,),
    )

    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            """
            INSERT INTO journal_entries (
                transaction_id,
                account_id,
                amount_cents,
                entry_type
            )
            VALUES (?, ?, ?, ?)
            """,
            (transaction_id, str(uuid4()), 10000, "debit"),
        )


def test_schema_rejects_missing_transaction_reference(database) -> None:
    """Reject entries associated with nonexistent transactions."""
    account_id = str(uuid4())

    database.execute(
        "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
        (account_id, "Cash", "asset"),
    )

    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            """
            INSERT INTO journal_entries (
                transaction_id,
                account_id,
                amount_cents,
                entry_type
            )
            VALUES (?, ?, ?, ?)
            """,
            (str(uuid4()), account_id, 10000, "credit"),
        )


def test_schema_rejects_duplicate_account_id(database) -> None:
    """Prevent duplicate accounting account identifiers."""
    account_id = str(uuid4())

    database.execute(
        "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
        (account_id, "Cash", "asset"),
    )

    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
            (account_id, "Another Account", "asset"),
        )


def test_schema_rejects_non_integer_amount(database) -> None:
    """Reject fractional monetary storage in a STRICT table."""
    account_id = str(uuid4())
    transaction_id = str(uuid4())

    database.execute(
        "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
        (account_id, "Cash", "asset"),
    )

    database.execute(
        "INSERT INTO journal_transactions (id) VALUES (?)",
        (transaction_id,),
    )

    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            """
            INSERT INTO journal_entries (
                transaction_id,
                account_id,
                amount_cents,
                entry_type
            )
            VALUES (?, ?, ?, ?)
            """,
            (transaction_id, account_id, 10.5, "debit"),
        )
