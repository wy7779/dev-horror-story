#!/usr/bin/env python3
"""Validate /output/entry.txt against the bounty rules.

Gate (from the kit's RULES.txt): /output/entry.txt must be UTF-8 text
of 1 to 200 characters, not only white space. The task also requires
exactly one sentence naming a real developer nightmare.
"""

from pathlib import Path
import sys

ENTRY_PATH = Path("/output/entry.txt")
MAX_CHARS = 200

NIGHTMARE_WORDS = (
    "rm -rf",
    "backup",
    "deploy",
    "production",
    "database",
    "password",
    "Friday",
)


def fail(message):
    print(f"FAIL: {message}")
    return False


def main():
    ok = True
    if not ENTRY_PATH.exists():
        print(f"FAIL: {ENTRY_PATH} does not exist")
        return 1
    raw = ENTRY_PATH.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"FAIL: not valid UTF-8: {exc}")
        return 1
    if not text.strip():
        ok = fail("entry is only white space") and ok
    if len(text) < 1 or len(text) > MAX_CHARS:
        ok = fail(f"length {len(text)} not in 1..{MAX_CHARS}") and ok
    if text != text.strip():
        ok = fail("leading or trailing white space") and ok
    if "\n" in text or "\r" in text:
        ok = fail("entry spans more than one line") and ok
    if not text.endswith("."):
        ok = fail("entry does not end with a period") and ok
    if text[:-1].count(".") or text.count("!") or text.count("?"):
        ok = fail("more than one sentence-ending mark") and ok
    if not any(word in text for word in NIGHTMARE_WORDS):
        ok = fail("no recognisable developer nightmare named") and ok
    if ok:
        print(f"PASS: {len(text)} characters, one sentence")
        print(text)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
