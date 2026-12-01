#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line (max 160 characters) for an
everyday habit / minor life bug to /output/entry.txt.

Deterministic, offline, standard library only.
"""

import os

ENTRY = "Fixed: snooze pressed 9 times in 12 minutes. Root cause: the button works. The user does not."


def validate_entry(text):
    """Validate a release-notes entry.

    Rules: 1-160 characters, not only whitespace, and no newline at
    either end. Raises ValueError with a clear message on failure.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.startswith("\n") or text.endswith("\n"):
        raise ValueError("entry must not start or end with a newline")
    return text


def main():
    text = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
