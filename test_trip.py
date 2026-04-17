import trip


def test_interests_are_cleaned():
    assert trip.read_interests(" Food, street  art,food,, Museums ") == ["Food", "street art", "Museums"]
    assert trip.read_interests(" , ") == []


def test_group_and_needs():
    assert trip.describe_group("Couple") == "a couple"
    assert trip.describe_group("Friends", " vegetarian \n food ") == "a group of friends. Also respect: vegetarian food"
    assert len(trip.describe_group("Couple", "x" * 999)) < 250
