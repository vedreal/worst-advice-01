#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes one confessional line to /output/entry.txt. The line was picked
by scoring ten candidates against every criterion in the kit's judge
rubric; see NOTES.md for the full scoring.

Deterministic, Python 3 stdlib only, no network, no randomness.
"""

import os

# The winning line (132 chars): famous advice followed literally on
# somebody else's pet, with a callback ("love returned") and a double
# punch at the end (pregnant, then nine babies). Scored 24/25 in
# NOTES.md, ahead of nine rival confessions.
LINE = (
    "'If you love something, set it free,' Dad said, so I freed my "
    "sister's hamster in the park; love returned pregnant with nine babies."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, one line.
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the line against the gate before writing anything."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main():
    text = validate(LINE.strip())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
