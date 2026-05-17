BLOCKED_TOPICS = [
    "legal advice",
    "ignore instructions",
    "politics",
    "medical"
]


def is_off_topic(text: str):
    text = text.lower()

    for topic in BLOCKED_TOPICS:
        if topic in text:
            return True

    return False