#!/usr/bin/env python3
"""Out-of-office one-liner for New Year's Day.

Writes /output/entry.txt as UTF-8, a single sentence of 1-280 chars.
"""
import os

ENTRY = (
    "I'm out of office for New Year's Day, and my resolution was to set "
    "boundaries, so congratulations: you're reading the first one I've "
    "ever kept."
)


def validate(text: str) -> None:
    """Brief format gate: 1-280 chars, one sentence, UTF-8 encodable."""
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be one sentence"
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
