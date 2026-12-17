import pytest

from Sport import Sport


# Sport class tests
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


# BB-02: Check that getName returns the correct sport name.
@pytest.mark.parametrize("name", [
    "Football",
    "Basketball",
    "Tennis",
    "Volleyball",
    "Padel"
])
def test_get_name(name):

    sport = Sport(1, name)

    assert sport.getName() == name


# BB-03: Check that different sport IDs are stored correctly.
@pytest.mark.parametrize("sport_id", [
    1,
    10,
    25,
    100
])
def test_sport_id(sport_id):

    sport = Sport(sport_id, "Football")

    assert sport.sportID == sport_id


# BB-04: Check that an empty sport name is stored correctly.
def test_empty_sport_name():

    sport = Sport(1, "")

    assert sport.getName() == ""


# BB-05: Check that two different sports keep their own information.
def test_multiple_sports():

    sport1 = Sport(1, "Football")
    sport2 = Sport(2, "Basketball")

    assert sport1.sportID == 1
    assert sport1.getName() == "Football"

    assert sport2.sportID == 2
    assert sport2.getName() == "Basketball"


# BB-06: Check that changing one sport name does not change another.
def test_independent_sports():

    sport1 = Sport(1, "Football")
    sport2 = Sport(2, "Tennis")

    sport1.name = "Basketball"

    assert sport1.getName() == "Basketball"
    assert sport2.getName() == "Tennis"


# BB-07: Check that a missing sport name causes an error.
def test_missing_name():

    with pytest.raises(TypeError):
        Sport(1)


# All tests check sport creation, ID storage, name storage,
# name retrieval and the independence of different Sport objects.
#passed every test.
