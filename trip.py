"""Everything about a trip that needs no AI, so it can be tested without a key."""
from datetime import date, timedelta


def read_interests(text):
    """Split at commas, drop empty parts and repeated words, keep the order."""
    interests = {}
    for part in text.split(","):
        word = " ".join(part.split())
        if word:
            interests.setdefault(word.lower(), word)
    return list(interests.values())


GROUPS = {
    "Alone": "one person travelling alone, so prefer safe areas and places where it is easy to meet people",
    "Couple": "a couple",
    "Family with children": "a family with children, so keep walks short, plan breaks and end the day early",
    "Friends": "a group of friends",
    "Older travellers": "older travellers, so avoid long stairs and steep climbs and plan breaks",
}


def describe_group(group, needs=""):
    needs = " ".join(needs.split())[:200]
    return f"{GROUPS[group]}. Also respect: {needs}" if needs else GROUPS[group]


def read_start(text, today=None):
    """Return the first day of the trip, or None when the field is empty."""
    text = (text or "").strip()
    if not text:
        return None
    try:
        start = date.fromisoformat(text)
    except ValueError:
        raise ValueError("Write the first day like 2026-03-25.") from None
    if start < (today or date.today()):
        raise ValueError("The first day is in the past.")
    return start


def describe_dates(start, days):
    """Weekdays matter, because many museums are closed on one of them."""
    if not start:
        return "The dates are not fixed yet."
    names = [f"{start + timedelta(days=i):%A, %d %B %Y}" for i in range(days)]
    return f"The days are: {'; '.join(names)}. Do not plan places that are usually closed on that weekday."
