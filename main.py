#!/usr/bin/env python3
"""Write the snooze-excuse entry line to the output directory.

The entry is a single sentence. It is validated before writing so a
truncated or multi-line edit fails loudly instead of producing a
malformed submission.
"""

import os
from pathlib import Path

ENTRY = (
    "Five more minutes, I beg you \u2014 my dream just reached the part "
    "where I'm rich, rested, and a person who wakes up on the first alarm."
)

EXPECTED_LENGTH = 131


def validate(text: str) -> str:
    """Return text unchanged, or raise if it is not one clean line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry must be {EXPECTED_LENGTH} characters, got {len(text)}"
        )
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        validate(ENTRY) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
