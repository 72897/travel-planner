"""Everything about a trip that needs no AI, so it can be tested without a key."""
import re
import unicodedata
import uuid
from datetime import date, datetime, timedelta, timezone


MAX_INTERESTS = 10


def read_interests(text):
    """Split at commas, drop empty parts and repeated words, keep the order and at most ten."""
    interests = {}
    for part in text.split(","):
        word = " ".join(part.split())[:40]
        if word:
            interests.setdefault(word.lower(), word)
    return list(interests.values())[:MAX_INTERESTS]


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


def split_days(plan, days):
    """Find the text of each day by its heading, such as "## Day 2: Old town"."""
    parts = re.split(r"^#+[ \t*]*Day[ \t]+(\d+)\b", plan, flags=re.MULTILINE | re.IGNORECASE)
    found = {int(number): text for number, text in zip(parts[1::2], parts[2::2])}
    return [found.get(day, "").strip(" :*-\n\u2013\u2014") for day in range(1, days + 1)]


def _escape(text):
    return text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _fold(line):
    """The format allows 75 bytes in a line. Longer ones continue on the next line after a space."""
    pieces, piece = [], ""
    for char in line:
        if len((piece + char).encode()) > 74:
            pieces.append(piece)
            piece = ""
        piece += char
    return "\r\n ".join([*pieces, piece])


def calendar(city, start, days, plan):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Travel Planner//EN"]
    for i, text in enumerate(split_days(plan, days)):
        day = start + timedelta(days=i)
        lines += [
            "BEGIN:VEVENT",
            f"UID:{day:%Y%m%d}-{i}-{uuid.uuid4().hex}@travel-planner",
            f"DTSTAMP:{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}",
            f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
            f"DTEND;VALUE=DATE:{day + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{_escape(f'{city}, day {i + 1}')}",
            f"DESCRIPTION:{_escape(text)}",
            "END:VEVENT",
        ]
    return "\r\n".join(_fold(line) for line in [*lines, "END:VCALENDAR"]) + "\r\n"


def safe_name(city):
    """"São Paulo / Brazil" -> "sao-paulo-brazil", which every system accepts."""
    plain = unicodedata.normalize("NFKD", city).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")[:40] or "trip"


EXTRAS = {
    "Family with children": ["Snacks and water for the way", "Small games or books", "Wet wipes"],
    "Older travellers": ["Medicine for the whole trip and the prescription", "Comfortable shoes"],
    "Alone": ["Address of the hotel on paper", "Copy of the ID for somebody at home"],
}


def packing_list(group, days):
    """Fixed rules instead of the AI: always the same, instant and free."""
    clothes = min(days, 5) + 1
    items = [
        "ID card or passport, tickets, some cash",
        "Phone charger and power bank",
        f"{clothes} sets of clothes" + (" and a small bag for washing" if days > 5 else ""),
        "Toothbrush, soap, sun cream",
        "Personal medicine",
        *EXTRAS.get(group, []),
    ]
    return "## What to pack\n\n" + "\n".join(f"- [ ] {item}" for item in items)


PARTS = {"Hotel": 40, "Food": 25, "Travel": 20, "Tickets and extras": 15}


def budget_table(total, days):
    """One hotel night less than days, but at least one. Rounding differences go to the last part."""
    total = int(total or 0)
    if total <= 0:
        return ""
    nights = max(1, days - 1)
    rows, left = [], total
    for i, (name, percent) in enumerate(PARTS.items()):
        amount = left if i == len(PARTS) - 1 else round(total * percent / 100)
        left -= amount
        unit = nights if name == "Hotel" else days
        rows.append(f"| {name} | {amount:,} | {amount // unit:,} per {'night' if name == 'Hotel' else 'day'} |")
    return "\n".join(["## Budget", "", "| For | Total | Average |", "| --- | ---: | ---: |", *rows])


def countdown(start, today=None):
    if not start:
        return ""
    left = (start - (today or date.today())).days
    return "The trip starts today." if left == 0 else f"{left} {'day' if left == 1 else 'days'} to go."
