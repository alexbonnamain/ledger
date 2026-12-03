
"""SQLite persistence for LEDGER journal transactions."""

from pathlib import Path

from ledger.domain.journal_transaction import JournalTransaction
from ledger.infrastructure.database import connect_database


def save_journal_transaction(
    database_path: Path,
    transaction: JournalTransaction,
) -> None:
    """Atomically persist a validated journal transaction.

    All entries are committed together, or none are committed.
    Referenced accounting accounts must already exist.
    """
    if not isinstance(transaction, JournalTransaction):
        raise TypeError(
            "Transaction must be a JournalTransaction object."
        )

    connection = connect_database(database_path)

    try:
        connection.execute(
            """
            INSERT INTO journal_transactions (id)
            VALUES (?)
            """,
            (str(transaction.id),),
        )

        for entry in transaction.entries:
            amount_cents = int(
                entry.amount.amount * 100
            )

            connection.execute(
                """
                INSERT INTO journal_entries (
                    transaction_id,
                    account_id,
                    amount_cents,
                    entry_type
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    str(transaction.id),
                    str(entry.account_id),
                    amount_cents,
                    entry.type.value,
                ),
            )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
