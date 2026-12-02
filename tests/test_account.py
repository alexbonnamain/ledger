"""
Unit tests for the LEDGER Account model.

"""

from dataclasses import FrozenInstanceError
from uuid import uuid4

import pytest

from ledger.domain.account import Account, AccountType


def test_account_accepts_valid_data() -> None:

    """
    Create an account with valid properties.
    
    """
    account_id = uuid4()

    account = Account(
        id=account_id,
        name="Cash",
        type=AccountType.ASSET,
    )

    assert account.id == account_id
    assert account.name == "Cash"
    assert account.type == AccountType.ASSET


@pytest.mark.parametrize("account_type", list(AccountType))
def test_account_accepts_all_account_types(
    account_type: AccountType,
) -> None:
    
    """
    Accept each supported accounting classification."""
    account = Account(
        id=uuid4(),
        name="Test Account",
        type=account_type,
    )

    assert account.type == account_type


@pytest.mark.parametrize("name", ["", " ", "\t", "\n"])
def test_account_rejects_empty_names(name: str) -> None:
    """Reject empty or whitespace-only account names."""
    with pytest.raises(
        ValueError,
        match="Account name cannot be empty",
    ):
        Account(uuid4(), name, AccountType.ASSET)


def test_account_rejects_invalid_id() -> None:
    """Reject account identifiers that are not UUIDs."""
    with pytest.raises(
        TypeError,
        match="Account ID must be a UUID",
    ):
        Account("123", "Cash", AccountType.ASSET)


def test_account_rejects_invalid_name_type() -> None:
    """Reject account names that are not strings."""
    with pytest.raises(
        TypeError,
        match="Account name must be a string",
    ):
        Account(uuid4(), 123, AccountType.ASSET)


def test_account_rejects_invalid_account_type() -> None:
    """Reject unsupported accounting classifications."""
    with pytest.raises(
        TypeError,
        match="Account type must be an AccountType",
    ):
        Account(uuid4(), "Cash", "asset")


def test_account_is_immutable() -> None:
    """Prevent changes to account properties."""
    account = Account(
        id=uuid4(),
        name="Cash",
        type=AccountType.ASSET,
    )

    with pytest.raises(FrozenInstanceError):
        account.name = "Updated Cash"
