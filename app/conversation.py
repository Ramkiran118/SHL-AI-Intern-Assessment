from typing import List


def extract_user_context(messages: List[dict]):
    text = " ".join([
        m["content"] for m in messages
        if m["role"] == "user"
    ]).lower()

    return text


def needs_clarification(text: str):
    if len(text.split()) < 4:
        return True

    role_keywords = [
        "developer",
        "engineer",
        "manager",
        "analyst"
    ]

    for keyword in role_keywords:
        if keyword in text:
            return False

    return True