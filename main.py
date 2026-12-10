#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one horror story for developers, a single sentence of no more
than 200 characters, to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "On Friday at 5pm I ran rm -rf in what I thought was the test "
    "folder, and the backup that would have saved us was the first "
    "thing it deleted."
)

OUTPUT_PATH = Path("/output/entry.txt")

MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Refuse to write an entry that would fail the bounty gate."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, limit is {MAX_CHARS}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one line with no surrounding white space")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text[:-1].count(".") or text.count("!") or text.count("?"):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
