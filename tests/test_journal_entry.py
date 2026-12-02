
"""Unit tests for the LEDGER JournalEntry model."""

from dataclasses import FrozenInstanceError
from decimal import Decimal
from uuid import uuid4

import pytest

from ledger.domain.journal_entry import EntryType, JournalEntry
from ledger.domain.money import Money


@pytest.mark.parametrize("entry_type", list(EntryType))
def test_entry_accepts_valid_data(entry_type: EntryType) -> None:
    """Accept positive amounts for debit and credit entries."""
    account_id = uuid4()
    amount = Money(Decimal("100.00"))

    entry = JournalEntry(
        account_id=account_id,
        amount=amount,
        type=entry_type,
    )

    assert entry.account_id == account_id
    assert entry.amount == amount
    assert entry.type == entry_type


@pytest.mark.parametrize("value", ["0.00", "-50.00"])
def test_entry_rejects_non_positive_amounts(value: str) -> None:
    """Reject zero and negative accounting entries."""
    with pytest.raises(
        ValueError,
        match="Entry amount must be greater than zero",
    ):
        JournalEntry(
            account_id=uuid4(),
            amount=Money(Decimal(value)),
            type=EntryType.DEBIT,
        )


def test_entry_rejects_invalid_account_id() -> None:
    """Reject identifiers that are not UUID objects."""
    with pytest.raises(
        TypeError,
        match="Account ID must be a UUID",
    ):
        JournalEntry(
            account_id="invalid-id",
            amount=Money(Decimal("100.00")),
            type=EntryType.DEBIT,
        )


def test_entry_rejects_invalid_amount_type() -> None:
    """Reject amounts that are not Money objects."""
    with pytest.raises(
        TypeError,
        match="Entry amount must be a Money object",
    ):
        JournalEntry(
            account_id=uuid4(),
            amount=Decimal("100.00"),
            type=EntryType.DEBIT,
        )


def test_entry_rejects_invalid_entry_type() -> None:
    """Reject unsupported accounting entry types."""
    with pytest.raises(
        TypeError,
        match="Entry type must be an EntryType",
    ):
        JournalEntry(
            account_id=uuid4(),
            amount=Money(Decimal("100.00")),
            type="debit",
        )


def test_entry_is_immutable() -> None:
    """Prevent modifications to an existing entry."""
    entry = JournalEntry(
        account_id=uuid4(),
        amount=Money(Decimal("100.00")),
        type=EntryType.DEBIT,
    )

    with pytest.raises(FrozenInstanceError):
        entry.type = EntryType.CREDIT
