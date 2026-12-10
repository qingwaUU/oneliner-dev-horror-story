#!/usr/bin/env python3
"""One-sentence dev horror story entry for make.fun.

Writes a single 139-character horror story to /output/entry.txt.
Standard library only, deterministic, no network access.
"""

import os

ENTRY = (
    "At 9 a.m. I pushed our cloud API key to a public repo, "
    "and by 9:04 a bot had spun up $40,000 of crypto miners "
    "that nobody could switch off."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
