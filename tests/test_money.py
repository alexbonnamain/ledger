"""
Unit tests for the LEDGER Money value object.

"""

from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from ledger.domain.money import Money


def test_money_accepts_valid_amount() -> None:
    """Accept an amount with two decimal places."""
    money = Money(Decimal("10.50"))

    assert money.amount == Decimal("10.50")


def test_money_accepts_zero() -> None:
    """Accept zero as a valid monetary amount."""
    money = Money(Decimal("0.00"))

    assert money.amount == Decimal("0.00")


def test_money_accepts_negative_amount() -> None:
    """Allow negative values at the money representation level."""
    money = Money(Decimal("-10.50"))

    assert money.amount == Decimal("-10.50")


def test_money_rejects_excess_decimal_places() -> None:
    """Reject amounts with more than two decimal places."""
    with pytest.raises(
        ValueError,
        match="Money supports at most two decimal places",
    ):
        Money(Decimal("10.123"))


def test_money_rejects_infinity() -> None:
    """Reject infinite monetary amounts."""
    with pytest.raises(
        ValueError,
        match="Money amount must be finite",
    ):
        Money(Decimal("Infinity"))


def test_money_rejects_nan() -> None:
    """Reject undefined numeric values."""
    with pytest.raises(
        ValueError,
        match="Money amount must be finite",
    ):
        Money(Decimal("NaN"))


def test_money_rejects_float() -> None:
    """Reject floating-point values."""
    with pytest.raises(
        TypeError,
        match="Money amount must be a Decimal",
    ):
        Money(10.50)


def test_money_is_immutable() -> None:
    """Prevent modification of an existing Money object."""
    money = Money(Decimal("10.50"))

    with pytest.raises(FrozenInstanceError):
        money.amount = Decimal("20.00")


def test_money_rejects_excess_trailing_zeros() -> None:
    """Enforce the current strict two-decimal-place policy."""
    with pytest.raises(
        ValueError,
        match="Money supports at most two decimal places",
    ):
        Money(Decimal("10.500"))
