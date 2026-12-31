import re
import unicodedata


NAME_INTRO = re.compile(r"^my name is( |$)", re.IGNORECASE)


def extract_name(message: str) -> str | None:
    """Read an explicit introduction without lowercasing the name."""
    text = " ".join(message.split())
    intro = NAME_INTRO.match(text)
    if not intro:
        return None

    name = text[intro.end() :].rstrip("!. ")
    # Allow compound names and Unicode letters, including Tamil vowel marks.
    for part in re.split(r"[- '’]", name):
        if not part or not part[0].isalpha():
            return None
        if not all(c.isalpha() or unicodedata.category(c).startswith("M") for c in part):
            return None
    return name
