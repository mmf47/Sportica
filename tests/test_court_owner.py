"""Unit tests for the CourtOwner class (user stories RAMM-02 and RAMM-06)."""
from __future__ import annotations
from typing import Literal

import pytest

from CourtOwner import (
    CourtOwner,
    MAX_COURTS_PER_OWNER,
    MAX_HOURLY_PRICE,
    MIN_HOURLY_PRICE,
)

OWNER_ID = "owner-1"
OTHER_OWNER_ID = "owner-2"
VALID_PRICE = 25.0


@pytest.fixture
def owner():
    """A verified court owner with no courts yet."""
    return CourtOwner(OWNER_ID, "Sara Ali", True)


@pytest.fixture
def owner_with_court(owner: CourtOwner[str, str]):
    """The same owner with one court, C1, already added."""
    owner.addCourt("C1", "Main Court", VALID_PRICE, hasOwnershipProof=True)
    return owner


# --- RAMM-02: add court ---------------------------------------------------

def test_add_court_with_proof_stores_court(owner: CourtOwner[str, str]):
    court = owner.addCourt("C1", "Main Court", VALID_PRICE, hasOwnershipProof=True)

    assert court["courtName"] == "Main Court"
    assert court["hourlyPrice"] == VALID_PRICE
    assert court["isActive"] is True
    assert "C1" in owner.courts


def test_add_court_without_proof_is_rejected(owner: CourtOwner[str, str]):
    with pytest.raises(ValueError, match="Court was not added"):
        owner.addCourt("C1", "Main Court", VALID_PRICE, hasOwnershipProof=False)

    assert owner.courts == {}


@pytest.mark.parametrize(
    "price",
    [MIN_HOURLY_PRICE, MAX_HOURLY_PRICE],
    ids=["lower-boundary", "upper-boundary"],
)
def test_add_court_accepts_boundary_prices(owner: CourtOwner[str, str], price: float):
    court = owner.addCourt("C1", "Main Court", price, hasOwnershipProof=True)

    assert court["hourlyPrice"] == price


@pytest.mark.parametrize(
    "price",
    [MIN_HOURLY_PRICE - 0.01, MAX_HOURLY_PRICE + 0.01, 0, -5],
    ids=["just-below-min", "just-above-max", "zero", "negative"],
)
def test_add_court_rejects_prices_outside_range(owner: CourtOwner[str, str], price: float | Literal[0] | Literal[-5]):
    with pytest.raises(ValueError):
        owner.addCourt("C1", "Main Court", price, hasOwnershipProof=True)


def test_add_court_rejects_more_than_max_courts(owner: CourtOwner[str, str]):
    for i in range(MAX_COURTS_PER_OWNER):
        owner.addCourt(f"C{i}", f"Court {i}", VALID_PRICE, hasOwnershipProof=True)

    with pytest.raises(ValueError, match="Maximum number of courts"):
        owner.addCourt("EXTRA", "One too many", VALID_PRICE, hasOwnershipProof=True)


def test_add_court_with_duplicate_id_is_rejected(owner: CourtOwner[str, str]):
    owner.addCourt("C1", "Main Court", VALID_PRICE, hasOwnershipProof=True)

    with pytest.raises(ValueError):
        owner.addCourt("C1", "Another Court", VALID_PRICE, hasOwnershipProof=True)


# --- RAMM-06: update price ------------------------------------------------

def test_update_price_by_owner_changes_price(owner_with_court: CourtOwner[str, str]):
    updated = owner_with_court.updateCourtPrice(
        courtId="C1", newPrice=40.0, requesterOwnerId=OWNER_ID
    )

    assert updated["hourlyPrice"] == 40.0


def test_update_price_by_other_owner_is_denied(owner_with_court: CourtOwner[str, str]):
    with pytest.raises(PermissionError, match="Access denied"):
        owner_with_court.updateCourtPrice(
            courtId="C1", newPrice=40.0, requesterOwnerId=OTHER_OWNER_ID
        )

    assert owner_with_court.courts["C1"]["hourlyPrice"] == VALID_PRICE


def test_update_price_for_unknown_court_raises_key_error(owner_with_court: CourtOwner[str, str]):
    with pytest.raises(KeyError, match="Court not found"):
        owner_with_court.updateCourtPrice(
            courtId="NOPE", newPrice=40.0, requesterOwnerId=OWNER_ID
        )


@pytest.mark.parametrize(
    "bad_price",
    [MIN_HOURLY_PRICE - 0.01, MAX_HOURLY_PRICE + 0.01, -1],
    ids=["below-min", "above-max", "negative"],
)
def test_update_price_rejects_invalid_price(owner_with_court: CourtOwner[str, str], bad_price: float | Literal[-1]):
    with pytest.raises(ValueError):
        owner_with_court.updateCourtPrice(
            courtId="C1", newPrice=bad_price, requesterOwnerId=OWNER_ID
        )

    assert owner_with_court.courts["C1"]["hourlyPrice"] == VALID_PRICE


# --- Constructor and listing ---------------------------------------------

@pytest.mark.parametrize("bad_name", ["", None], ids=["empty", "none"])
def test_owner_requires_a_name(bad_name: None | Literal['']):
    with pytest.raises(ValueError):
        CourtOwner(OWNER_ID, bad_name, True)


def test_list_court_ids_is_empty_for_new_owner(owner: CourtOwner[str, str]):
    assert list(owner.listCourtIds()) == []


def test_list_court_ids_returns_all_added_courts(owner: CourtOwner[str, str]):
    owner.addCourt("C1", "Main", VALID_PRICE, hasOwnershipProof=True)
    owner.addCourt("C2", "Side", VALID_PRICE, hasOwnershipProof=True)

    assert set(owner.listCourtIds()) == {"C1", "C2"}

@pytest.mark.parametrize(
    "missing_proof",
    [False, None, 0, ""],
    ids=["false", "none", "zero", "empty-string"],
)
def test_add_court_rejects_any_missing_proof_value(owner: CourtOwner[str, str], missing_proof):
    with pytest.raises(ValueError, match="Court was not added"):
        owner.addCourt("C1", "Main Court", VALID_PRICE, hasOwnershipProof=missing_proof)

    assert owner.courts == {}


def test_list_court_ids_with_a_single_court(owner_with_court: CourtOwner[str, str]):
    assert list(owner_with_court.listCourtIds()) == ["C1"]