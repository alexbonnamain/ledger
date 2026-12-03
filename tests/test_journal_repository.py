
"""Tests for SQLite journal transaction persistence."""

import sqlite3
from decimal import Decimal
from pathlib import Path
from uuid import UUID, uuid4

import pytest

from ledger.domain.journal_entry import EntryType, JournalEntry
from ledger.domain.journal_transaction import JournalTransaction
from ledger.domain.money import Money
from ledger.infrastructure.database import connect_database
from ledger.infrastructure.journal_repository import save_journal_transaction
from ledger.infrastructure.schema import create_schema


@pytest.fixture
def database_path(tmp_path: Path) -> Path:
    """Create an isolated database with two accounting accounts."""
    path = tmp_path / "ledger_test.sqlite3"

    connection = connect_database(path)

    try:
        create_schema(connection)

        connection.execute(
            "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
            (str(uuid4()), "Cash", "asset"),
        )

        connection.execute(
            "INSERT INTO accounts (id, name, type) VALUES (?, ?, ?)",
            (str(uuid4()), "Capital", "equity"),
        )

        connection.commit()

    finally:
        connection.close()

    return path


def get_account_ids(database_path: Path) -> tuple[UUID, UUID]:
    """Retrieve the two test account identifiers."""
    connection = connect_database(database_path)

    try:
        rows = connection.execute(
            "SELECT id FROM accounts ORDER BY name"
        ).fetchall()

        return UUID(rows[0][0]), UUID(rows[1][0])

    finally:
        connection.close()


def make_transaction(
    debit_account_id: UUID,
    credit_account_id: UUID,
    amount: str = "100.00",
) -> JournalTransaction:
    """Create a balanced journal transaction."""
    entries = (
        JournalEntry(
            account_id=debit_account_id,
            amount=Money(Decimal(amount)),
            type=EntryType.DEBIT,
        ),
        JournalEntry(
            account_id=credit_account_id,
            amount=Money(Decimal(amount)),
            type=EntryType.CREDIT,
        ),
    )

    return JournalTransaction(
        id=uuid4(),
        entries=entries,
    )


def count_records(database_path: Path) -> tuple[int, int]:
    """Count persisted transactions and journal entries."""
    connection = connect_database(database_path)

    try:
        transaction_count = connection.execute(
            "SELECT COUNT(*) FROM journal_transactions"
        ).fetchone()[0]

        entry_count = connection.execute(
            "SELECT COUNT(*) FROM journal_entries"
        ).fetchone()[0]

        return transaction_count, entry_count

    finally:
        connection.close()


def test_repository_saves_balanced_transaction(
    database_path: Path,
) -> None:
    """Persist a valid transaction and all its entries."""
    debit_id, credit_id = get_account_ids(database_path)

    transaction = make_transaction(debit_id, credit_id)

    save_journal_transaction(database_path, transaction)

    assert count_records(database_path) == (1, 2)


def test_repository_stores_amounts_as_integer_cents(
    database_path: Path,
) -> None:
    """Store exact monetary amounts as integer cents."""
    debit_id, credit_id = get_account_ids(database_path)

    transaction = make_transaction(
        debit_id,
        credit_id,
        amount="10.50",
    )

    save_journal_transaction(database_path, transaction)

    connection = connect_database(database_path)

    try:
        rows = connection.execute(
            """
            SELECT amount_cents, typeof(amount_cents)
            FROM journal_entries
            ORDER BY id
            """
        ).fetchall()

        assert rows == [
            (1050, "integer"),
            (1050, "integer"),
        ]

    finally:
        connection.close()


def test_repository_rolls_back_missing_account(
    database_path: Path,
) -> None:
    """Roll back every entry when a referenced account is missing."""
    valid_account_id, _ = get_account_ids(database_path)

    transaction = make_transaction(
        valid_account_id,
        uuid4(),
    )

    with pytest.raises(sqlite3.IntegrityError):
        save_journal_transaction(database_path, transaction)

    assert count_records(database_path) == (0, 0)


def test_repository_rejects_duplicate_transaction(
    database_path: Path,
) -> None:
    """Reject duplicate transaction identifiers."""
    debit_id, credit_id = get_account_ids(database_path)

    transaction = make_transaction(debit_id, credit_id)

    save_journal_transaction(database_path, transaction)

    with pytest.raises(sqlite3.IntegrityError):
        save_journal_transaction(database_path, transaction)

    assert count_records(database_path) == (1, 2)


def test_repository_rejects_invalid_transaction_type(
    database_path: Path,
) -> None:
    """Reject objects that are not JournalTransaction instances."""
    with pytest.raises(
        TypeError,
        match="Transaction must be a JournalTransaction object",
    ):
        save_journal_transaction(database_path, "invalid")

    assert count_records(database_path) == (0, 0)


def test_repository_rolls_back_integer_overflow(
    database_path: Path,
) -> None:
    """Roll back when a monetary amount exceeds SQLite integer limits."""
    debit_id, credit_id = get_account_ids(database_path)

    transaction = make_transaction(
        debit_id,
        credit_id,
        amount="92233720368547758.08",
    )

    with pytest.raises(OverflowError):
        save_journal_transaction(database_path, transaction)

    assert count_records(database_path) == (0, 0)
