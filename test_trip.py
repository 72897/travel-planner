import trip


def test_interests_are_cleaned():
    assert trip.read_interests(" Food, street  art,food,, Museums ") == ["Food", "street art", "Museums"]
    assert trip.read_interests(" , ") == []
