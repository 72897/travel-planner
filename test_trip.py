from datetime import date

import pytest

import trip


def test_interests_are_cleaned():
    assert trip.read_interests(" Food, street  art,food,, Museums ") == ["Food", "street art", "Museums"]
    assert trip.read_interests(" , ") == []


def test_group_and_needs():
    assert trip.describe_group("Couple") == "a couple"
    assert trip.describe_group("Friends", " vegetarian \n food ") == "a group of friends. Also respect: vegetarian food"
    assert len(trip.describe_group("Couple", "x" * 999)) < 250


def test_dates():
    today = date(2026, 1, 10)
    assert trip.read_start("", today) is None
    assert trip.read_start(" 2026-02-28 ", today) == date(2026, 2, 28)
    for wrong in ("28/02/2026", "2026-02-30", "2026-01-09"):
        with pytest.raises(ValueError):
            trip.read_start(wrong, today)
    text = trip.describe_dates(date(2026, 2, 28), 2)
    assert "Saturday, 28 February 2026; Sunday, 01 March 2026" in text
    assert "not fixed" in trip.describe_dates(None, 2)
