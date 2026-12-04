"""SQLite journal transaction retrieval for LEDGER."""

from decimal import Decimal
from pathlib import Path
from uuid import UUID

from ledger.domain.journal_entry import EntryType, JournalEntry
from ledger.domain.journal_transaction import JournalTransaction
from ledger.domain.money import Money
from ledger.infrastructure.database import connect_database


def get_journal_transaction(
    database_path: Path,
    transaction_id: UUID,
) -> JournalTransaction | None:
    """Retrieve a complete, validated journal transaction by ID.

    Return None when the transaction does not exist.
    Raise an error if stored journal data is inconsistent.
    """
    if not isinstance(transaction_id, UUID):
        raise TypeError("Transaction ID must be a UUID.")

    connection = connect_database(database_path)

    try:
        transaction_row = connection.execute(
            """
            SELECT id
            FROM journal_transactions
            WHERE id = ?
            """,
            (str(transaction_id),),
        ).fetchone()

        if transaction_row is None:
            return None

        entry_rows = connection.execute(
            """
            SELECT account_id, amount_cents, entry_type
            FROM journal_entries
            WHERE transaction_id = ?
            ORDER BY id
            """,
            (str(transaction_id),),
        ).fetchall()

        entries = tuple(
            JournalEntry(
                account_id=UUID(account_id),
                amount=Money(
                    Decimal(amount_cents) / 100
                ),
                type=EntryType(entry_type),
            )
            for account_id, amount_cents, entry_type in entry_rows
        )

        try:
            return JournalTransaction(
                id=UUID(transaction_row[0]),
                entries=entries,
            )
        except (TypeError, ValueError) as exc:
            raise ValueError(
                "Stored journal transaction is invalid."
            ) from exc

    finally:
        connection.close()
