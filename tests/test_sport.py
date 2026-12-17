
import pytest

from Sport import Sport


# RAMM: Sport management
# BB-01: Create a sport with valid information.
@pytest.mark.parametrize("sport_id, name", [
    (1, "Football"),
    (2, "Basketball"),
    (3, "Tennis"),
    (4, "Padel"),
    (5, "Swimming")
])
def test_create_sport(sport_id, name):

    sport = Sport(sport_id, name)

    assert sport.sportID == sport_id
    assert sport.name == name


# RAMM: Sport management
# BB-02: Check that different sport names are stored correctly.
@pytest.mark.parametrize("name", [
    "Football",
    "Basketball",
    "Tennis",
    "Volleyball"
])
def test_sport_names(name):

    sport = Sport(1, name)

    assert sport.name == name


# RAMM: Sport management
# BB-03: Check that different sport IDs are stored correctly.
@pytest.mark.parametrize("sport_id", [
    1,
    10,
    25,
    100
])
def test_sport_ids(sport_id):

    sport = Sport(sport_id, "Football")

    assert sport.sportID == sport_id


# RAMM: Sport management
# BB-04: Check that an empty sport name is stored.
def test_empty_sport_name():

    sport = Sport(1, "")

    assert sport.name == ""


# RAMM: Sport management
# BB-05: Check that missing information causes an error.
def test_missing_name():

    with pytest.raises(TypeError):
        Sport(1)


# RAMM: Sport management
# BB-06: Check that missing information causes an error.
def test_missing_information():

    with pytest.raises(TypeError):
        Sport()


# RAMM: Sport management
# BB-07: Check that two different sports store their own information.
def test_multiple_sports():

    sport1 = Sport(1, "Football")
    sport2 = Sport(2, "Basketball")

    assert sport1.sportID == 1
    assert sport1.name == "Football"

    assert sport2.sportID == 2
    assert sport2.name == "Basketball"


# All tests check the creation of sports and the storage of their IDs
# and names. No defects are assumed until the tests are actually run.
