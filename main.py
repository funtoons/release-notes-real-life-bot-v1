#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line (max 160 characters) for an
everyday habit / minor life bug to /output/entry.txt.

Deterministic, offline, standard library only.
"""

import os

ENTRY = "Fixed: snooze pressed 9 times in 12 minutes. Root cause: the button works. The user does not."


def main():
    text = ENTRY
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
