
"""Unit tests for the LEDGER JournalTransaction model."""

from dataclasses import FrozenInstanceError
from decimal import Decimal
from uuid import uuid4

import pytest

from ledger.domain.journal_entry import EntryType, JournalEntry
from ledger.domain.journal_transaction import JournalTransaction
from ledger.domain.money import Money


def make_entry(value: str, entry_type: EntryType) -> JournalEntry:
    """Create a valid accounting entry for testing."""
    return JournalEntry(
        account_id=uuid4(),
        amount=Money(Decimal(value)),
        type=entry_type,
    )


def test_transaction_accepts_balanced_entries() -> None:
    """Accept a transaction when debits equal credits."""
    entries = (
        make_entry("100.00", EntryType.DEBIT),
        make_entry("100.00", EntryType.CREDIT),
    )

    transaction = JournalTransaction(uuid4(), entries)

    assert transaction.entries == entries


def test_transaction_rejects_unbalanced_entries() -> None:
    """Reject a transaction when debits differ from credits."""
    entries = (
        make_entry("100.00", EntryType.DEBIT),
        make_entry("90.00", EntryType.CREDIT),
    )

    with pytest.raises(
        ValueError,
        match="Transaction debits and credits must be balanced",
    ):
        JournalTransaction(uuid4(), entries)


def test_transaction_accepts_multiple_balanced_entries() -> None:
    """Accept transactions containing several balanced entries."""
    entries = (
        make_entry("60.00", EntryType.DEBIT),
        make_entry("40.00", EntryType.DEBIT),
        make_entry("100.00", EntryType.CREDIT),
    )

    transaction = JournalTransaction(uuid4(), entries)

    assert len(transaction.entries) == 3


@pytest.mark.parametrize("entries", [(), (None,)])
def test_transaction_rejects_insufficient_entries(
    entries: tuple,
) -> None:
    """Require at least two accounting entries."""
    with pytest.raises(
        ValueError,
        match="A transaction must contain at least two entries",
    ):
        JournalTransaction(uuid4(), entries)


def test_transaction_rejects_invalid_id() -> None:
    """Reject transaction identifiers that are not UUIDs."""
    entries = (
        make_entry("100.00", EntryType.DEBIT),
        make_entry("100.00", EntryType.CREDIT),
    )

    with pytest.raises(
        TypeError,
        match="Transaction ID must be a UUID",
    ):
        JournalTransaction("invalid-id", entries)


def test_transaction_rejects_list_entries() -> None:
    """Require an immutable tuple of accounting entries."""
    entries = [
        make_entry("100.00", EntryType.DEBIT),
        make_entry("100.00", EntryType.CREDIT),
    ]

    with pytest.raises(
        TypeError,
        match="Transaction entries must be a tuple",
    ):
        JournalTransaction(uuid4(), entries)


def test_transaction_rejects_invalid_entry_objects() -> None:
    """Reject entries that are not JournalEntry objects."""
    entries = (
        make_entry("100.00", EntryType.DEBIT),
        "invalid-entry",
    )

    with pytest.raises(
        TypeError,
        match="All transaction entries must be JournalEntry objects",
    ):
        JournalTransaction(uuid4(), entries)


def test_transaction_is_immutable() -> None:
    """Prevent changes to an existing transaction."""
    entries = (
        make_entry("100.00", EntryType.DEBIT),
        make_entry("100.00", EntryType.CREDIT),
    )

    transaction = JournalTransaction(uuid4(), entries)

    with pytest.raises(FrozenInstanceError):
        transaction.entries = ()
