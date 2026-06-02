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


def test_calendar_has_one_event_for_each_day():
    plan = "Intro\n\n## Day 1: Old town\n- 09:00 Fort, museum\n\n### **Day 2** \u2013 Beach\n- Swim; rest " + "x" * 200
    assert trip.split_days(plan, 3)[0].startswith("Old town")
    assert trip.split_days(plan, 3)[1].startswith("Beach")
    assert trip.split_days(plan, 3)[2] == ""
    text = trip.calendar("Goa, India", date(2026, 2, 28), 2, plan)
    assert text.count("BEGIN:VEVENT") == 2
    assert "SUMMARY:Goa\\, India\\, day 1\r\n" in text
    assert "DTSTART;VALUE=DATE:20260301\r\nDTEND;VALUE=DATE:20260302" in text
    assert all(len(line.encode()) <= 75 for line in text.split("\r\n"))
    assert "Fort\\, museum" in text.replace("\r\n ", "")


def test_interests_are_limited():
    many = trip.read_interests(",".join(f"thing {i}" for i in range(50)))
    assert len(many) == 10 and many[-1] == "thing 9"
    assert len(trip.read_interests("x" * 500)[0]) == 40


def test_file_names():
    assert trip.safe_name("S\u00e3o Paulo / Brazil") == "sao-paulo-brazil"
    assert trip.safe_name("../../etc") == "etc"
    assert trip.safe_name("\u092a\u0941\u0923\u0947") == "trip"


def test_packing_list():
    assert "2 sets of clothes\n" in trip.packing_list("Couple", 1)
    assert "6 sets of clothes and a small bag" in trip.packing_list("Couple", 7)
    assert "Wet wipes" in trip.packing_list("Family with children", 2)
    for group in trip.GROUPS:
        assert trip.packing_list(group, 3).count("- [ ]") >= 5


def test_budget_parts_add_up():
    table = trip.budget_table(10_001, 3)
    assert "| Hotel | 4,000 | 2,000 per night |" in table
    amounts = [int(row.split("|")[2].replace(",", "")) for row in table.splitlines()[4:]]
    assert sum(amounts) == 10_001
    assert trip.budget_table(None, 3) == trip.budget_table(-5, 3) == ""
    assert "per night" in trip.budget_table(100, 1)


def test_countdown():
    today = date(2026, 1, 30)
    assert trip.countdown(date(2026, 1, 30), today) == "The trip starts today."
    assert trip.countdown(date(2026, 1, 31), today) == "1 day to go."
    assert trip.countdown(date(2026, 2, 2), today) == "3 days to go."
    assert trip.countdown(None) == ""
