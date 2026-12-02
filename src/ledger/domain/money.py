"""
Money value object for the LEDGER financial domain.

"""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Money:
    """Represent an immutable monetary amount in Brazilian reais."""

    amount: Decimal

    def __post_init__(self) -> None:
        """Validate the monetary amount."""
        if not isinstance(self.amount, Decimal):
            raise TypeError("Money amount must be a Decimal.")

        if not self.amount.is_finite():
            raise ValueError("Money amount must be finite.")

        if self.amount.as_tuple().exponent < -2:
            raise ValueError("Money supports at most two decimal places.")
