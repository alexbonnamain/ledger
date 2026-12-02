
"""Journal entry models for the LEDGER financial domain."""

from dataclasses import dataclass
from enum import Enum
from uuid import UUID

from ledger.domain.money import Money


class EntryType(str, Enum):
    """Define the supported accounting entry types."""

    DEBIT = "debit"
    CREDIT = "credit"


@dataclass(frozen=True)
class JournalEntry:
    """Represent an immutable debit or credit entry."""

    account_id: UUID
    amount: Money
    type: EntryType

    def __post_init__(self) -> None:
        """Validate the accounting entry."""
        if not isinstance(self.account_id, UUID):
            raise TypeError("Account ID must be a UUID.")

        if not isinstance(self.amount, Money):
            raise TypeError("Entry amount must be a Money object.")

        if self.amount.amount <= 0:
            raise ValueError("Entry amount must be greater than zero.")

        if not isinstance(self.type, EntryType):
            raise TypeError("Entry type must be an EntryType.")
