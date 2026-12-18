"""Entry for make.fun's "One Line: The Fridge at Midnight" bounty.

Writes one funny one-line entry, then prints the same line to stdout.
"""

import os
import re

ENTRY = "I opened the fridge at midnight and the cold air hit me like a bouncer checking my ID, then waved me through because by now it knows I'm a regular."


def validate(entry):
    """Gate check: 1-280 chars, not all whitespace, exactly one sentence."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(entry)}")
    stripped = entry.strip()
    if not stripped.endswith("."):
        raise ValueError("entry must end with a period")
    # One sentence: no sentence break inside. A break is a period followed
    # by a space and a capital letter; periods in abbreviations do not
    # qualify, so they never trip this check.
    body = stripped[:-1]
    if re.search(r"\.\s+[A-Z]", body) or "!" in body or "?" in body:
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
