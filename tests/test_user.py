"""Black-box tests for the User class. Traces to RAMM-05 / US-01 (sign up and log in)."""

import pytest

from User import User

VALID_ID = 1
VALID_NAME = "Sam"
VALID_EMAIL = "sam@mail.com"
VALID_HASH = "hashed_password"


def makeUser() -> User:
    """Build a valid user for the tests."""
    return User(VALID_ID, VALID_NAME, VALID_EMAIL, VALID_HASH)


def testGetDetailsReturnsIdNameAndEmail():
    """RAMM-05: a valid user returns its public details."""
    details = makeUser().getDetails()
    assert details == {"userId": VALID_ID, "name": VALID_NAME, "email": VALID_EMAIL}


def testGetDetailsNeverExposesPasswordHash():
    """RAMM-05 / NFR-04: the password hash must not leave the class."""
    details = makeUser().getDetails()
    assert "passwordHash" not in details
    assert VALID_HASH not in details.values()


@pytest.mark.parametrize("userId", [0, 1, 999999])
def testUserIdBoundaryValuesAreStored(userId):
    """Boundary values for the ID: zero, smallest positive, very large."""
    user = User(userId, VALID_NAME, VALID_EMAIL, VALID_HASH)
    assert user.userId == userId


@pytest.mark.parametrize("name, email", [
    ("Sam", "sam@mail.com"),
    ("A", "a@b.co"),
    ("Long Name With Spaces", "long.name+tag@mail.com"),
])
def testDifferentValidNamesAndEmailsAreStored(name, email):
    """Valid partitions: short, normal and long names and emails."""
    user = User(VALID_ID, name, email, VALID_HASH)
    assert user.name == name
    assert user.email == email


def testMissingArgumentRaisesTypeError():
    """Error test: creating a user without a password hash fails."""
    with pytest.raises(TypeError):
        User(VALID_ID, VALID_NAME, VALID_EMAIL)