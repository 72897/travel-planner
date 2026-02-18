"""Everything about a trip that needs no AI, so it can be tested without a key."""


def read_interests(text):
    """Split at commas, drop empty parts and repeated words, keep the order."""
    interests = {}
    for part in text.split(","):
        word = " ".join(part.split())
        if word:
            interests.setdefault(word.lower(), word)
    return list(interests.values())
