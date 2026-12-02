"""

Account models for the LEDGER financial domain.

"""

from dataclasses import dataclass
from enum import Enum
from uuid import UUID


class AccountType(str, Enum):
    """Define the supported accounting account types."""

    ASSET = "asset"
    LIABILITY = "liability"
    EQUITY = "equity"
    REVENUE = "revenue"
    EXPENSE = "expense"


@dataclass(frozen=True)
class Account:
    """Represent an immutable accounting account."""

    id: UUID
    name: str
    type: AccountType

    def __post_init__(self) -> None:
        """Validate account properties."""
        if not isinstance(self.id, UUID):
            raise TypeError("Account ID must be a UUID.")

        if not isinstance(self.name, str):
            raise TypeError("Account name must be a string.")

        if not self.name.strip():
            raise ValueError("Account name cannot be empty.")

        if not isinstance(self.type, AccountType):
            raise TypeError("Account type must be an AccountType.")
