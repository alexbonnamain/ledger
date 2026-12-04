"""Application use case for recording journal transactions."""

from pathlib import Path

from ledger.domain.journal_transaction import JournalTransaction
from ledger.infrastructure.journal_repository import save_journal_transaction


def record_transaction(
    database_path: Path,
    transaction: JournalTransaction,
) -> None:
    """Record a validated financial transaction.

    Delegate persistence to the infrastructure layer.
    Propagate errors without hiding failed operations.
    """
    if not isinstance(transaction, JournalTransaction):
        raise TypeError(
            "Transaction must be a JournalTransaction object."
        )

    save_journal_transaction(
        database_path=database_path,
        transaction=transaction,
    )
