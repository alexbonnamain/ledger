"""Tests for SQLite journal transaction retrieval."""

from decimal import Decimal
from pathlib import Path
from uuid import UUID, uuid4

import pytest

from ledger.domain.journal_entry import EntryType, JournalEntry
from ledger.domain.journal_transaction import JournalTransaction
from ledger.domain.money import Money
from ledger.infrastructure.database import connect_database
from ledger.infrastructure.journal_reader import get_journal_transaction
from ledger.infrastructure.journal_repository import save_journal_transaction
from ledger.infrastructure.schema import create_schema


@pytest.fixture
def database(
    tmp_path: Path,
) -> tuple[Path, UUID, UUID]:
    """Create an isolated database with two accounting accounts."""
    database_path = tmp_path / "ledger_reader_test.sqlite3"
    debit_account_id = uuid4()
    credit_account_id = uuid4()

    connection = connect_database(database_path)

    try:
        create_schema(connection)

        connection.executemany(
            """
            INSERT INTO accounts (id, name, type)
            VALUES (?, ?, ?)
            """,
            [
                (str(debit_account_id), "Cash", "asset"),
                (str(credit_account_id), "Capital", "equity"),
            ],
        )
        connection.commit()

    finally:
        connection.close()

    return database_path, debit_account_id, credit_account_id


def make_transaction(
    debit_account_id: UUID,
    credit_account_id: UUID,
    amount: str = "100.00",
) -> JournalTransaction:
    """Build a balanced transaction using exact decimal amounts."""
    money = Money(Decimal(amount))

    return JournalTransaction(
        id=uuid4(),
        entries=(
            JournalEntry(
                account_id=debit_account_id,
                amount=money,
                type=EntryType.DEBIT,
            ),
            JournalEntry(
                account_id=credit_account_id,
                amount=money,
                type=EntryType.CREDIT,
            ),
        ),
    )


def test_reader_returns_saved_transaction(
    database: tuple[Path, UUID, UUID],
) -> None:
    """Retrieve a complete transaction after persistence."""
    database_path, debit_id, credit_id = database

    original = make_transaction(debit_id, credit_id)

    save_journal_transaction(database_path, original)

    restored = get_journal_transaction(
        database_path,
        original.id,
    )

    assert restored == original
    assert isinstance(restored, JournalTransaction)


def test_reader_preserves_exact_monetary_values(
    database: tuple[Path, UUID, UUID],
) -> None:
    """Restore monetary values without floating-point conversion."""
    database_path, debit_id, credit_id = database

    original = make_transaction(
        debit_id,
        credit_id,
        amount="10.37",
    )

    save_journal_transaction(database_path, original)

    restored = get_journal_transaction(
        database_path,
        original.id,
    )

    assert restored is not None

    assert all(
        entry.amount.amount == Decimal("10.37")
        for entry in restored.entries
    )

    assert all(
        isinstance(entry.amount.amount, Decimal)
        for entry in restored.entries
    )


def test_reader_returns_none_for_missing_transaction(
    database: tuple[Path, UUID, UUID],
) -> None:
    """Return None when the requested transaction does not exist."""
    database_path, _, _ = database

    result = get_journal_transaction(
        database_path,
        uuid4(),
    )

    assert result is None


def test_reader_rejects_invalid_transaction_id(
    database: tuple[Path, UUID, UUID],
) -> None:
    """Reject an identifier that is not a UUID."""
    database_path, _, _ = database

    with pytest.raises(
        TypeError,
        match="Transaction ID must be a UUID",
    ):
        get_journal_transaction(
            database_path,
            "invalid",
        )


def test_reader_rejects_transaction_without_entries(
    database: tuple[Path, UUID, UUID],
) -> None:
    """Detect a stored transaction with no journal entries."""
    database_path, _, _ = database
    transaction_id = uuid4()

    connection = connect_database(database_path)

    try:
        connection.execute(
            """
            INSERT INTO journal_transactions (id)
            VALUES (?)
            """,
            (str(transaction_id),),
        )
        connection.commit()

    finally:
        connection.close()

    with pytest.raises(
        ValueError,
        match="Stored journal transaction is invalid",
    ):
        get_journal_transaction(
            database_path,
            transaction_id,
        )


def test_reader_rejects_unbalanced_transaction(
    database: tuple[Path, UUID, UUID],
) -> None:
    """Detect inconsistent debit and credit totals in storage."""
    database_path, debit_id, credit_id = database
    transaction_id = uuid4()

    connection = connect_database(database_path)

    try:
        connection.execute(
            """
            INSERT INTO journal_transactions (id)
            VALUES (?)
            """,
            (str(transaction_id),),
        )

        connection.executemany(
            """
            INSERT INTO journal_entries (
                transaction_id,
                account_id,
                amount_cents,
                entry_type
            )
            VALUES (?, ?, ?, ?)
            """,
            [
                (
                    str(transaction_id),
                    str(debit_id),
                    10000,
                    "debit",
                ),
                (
                    str(transaction_id),
                    str(credit_id),
                    9000,
                    "credit",
                ),
            ],
        )

        connection.commit()

    finally:
        connection.close()

    with pytest.raises(
        ValueError,
        match="Stored journal transaction is invalid",
    ):
        get_journal_transaction(
            database_path,
            transaction_id,
        )
