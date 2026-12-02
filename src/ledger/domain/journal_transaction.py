
"""Journal transaction model for the LEDGER financial domain."""

from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

from ledger.domain.journal_entry import EntryType, JournalEntry


@dataclass(frozen=True)
class JournalTransaction:
    """Represent an immutable, balanced accounting transaction."""

    id: UUID
    entries: tuple[JournalEntry, ...]

    def __post_init__(self) -> None:
        """Validate the transaction and its accounting balance."""
        if not isinstance(self.id, UUID):
            raise TypeError("Transaction ID must be a UUID.")

        if not isinstance(self.entries, tuple):
            raise TypeError("Transaction entries must be a tuple.")

        if len(self.entries) < 2:
            raise ValueError(
                "A transaction must contain at least two entries."
            )

        if not all(
            isinstance(entry, JournalEntry) for entry in self.entries
        ):
            raise TypeError(
                "All transaction entries must be JournalEntry objects."
            )

        total_debits = sum(
            (
                entry.amount.amount
                for entry in self.entries
                if entry.type == EntryType.DEBIT
            ),
            Decimal("0.00"),
        )

        total_credits = sum(
            (
                entry.amount.amount
                for entry in self.entries
                if entry.type == EntryType.CREDIT
            ),
            Decimal("0.00"),
        )

        if total_debits != total_credits:
            raise ValueError(
                "Transaction debits and credits must be balanced."
            )
