"""One-line entry for the make.fun bounty "One Line: The Fridge at Midnight".

The joke is a single sentence: a midnight fridge raid, retold as if the cold
air were a nightclub bouncer. It checks your ID, then waves you through,
because by now you are a regular. The humour comes from treating a routine,
slightly shameful habit as a VIP ritual.
"""

import re
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight and the cold air hit me like a bouncer "
    "checking my ID, then waved me through because by now it knows I'm a regular."
)

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")

# A period followed by a space and a capital letter would mean the text is
# really two sentences pretending to be one, so it is not allowed mid-line.
SENTENCE_BREAK = re.compile(r"\.\s+[A-Z]")


def validate(line: str) -> None:
    """Raise ValueError unless *line* is one sentence ending in a period.

    The rules mirror the bounty gate, checked in the order a reader would
    notice a problem: the line must be non-blank, between 1 and 280
    characters long, a single sentence, and end with a full stop.
    Exclamation and question marks are out, because the line should land as
    one calm, deadpan statement rather than a shout or a question. A period
    mid-line followed by a space and a capital letter counts as a second
    sentence, even if the whole thing ends with a period.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    if any(mark in line for mark in ("!", "?")):
        raise ValueError("entry must not contain '!' or '?'")
    if SENTENCE_BREAK.search(line):
        raise ValueError("entry must be a single sentence")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Exact UTF-8 bytes, no trailing newline: the file must hold the line
    # and nothing else.
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))
    print(ENTRY)


if __name__ == "__main__":
    main()
