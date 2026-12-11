#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart popup line to /output/entry.txt.
Python 3 standard library only, no network. Deterministic: two runs
produce byte-identical output.
"""

import os

ENTRY = (
    "Restart required: your 40 tabs, half-written email to Priya, and the "
    "spreadsheet you finally understood will close in 10 minutes; the "
    "update fixes an icon you have never seen."
)


def main() -> None:
    # The gate accepts 1-199 characters of UTF-8 text. Check here so a
    # careless edit fails loudly instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(
            f"entry must be 1-199 characters, got {len(ENTRY)}"
        )
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    # The popup has to name the restart itself; without that phrase it
    # stops being the notification the contest asks for.
    if not ENTRY.startswith("Restart required:"):
        raise ValueError("entry must open as a restart popup")
    # The joke is the gap between what closes and what the update
    # fixes, so both halves have to stay in the line.
    if "will close in 10 minutes" not in ENTRY:
        raise ValueError("entry must keep the closing countdown")
    if not ENTRY.endswith("an icon you have never seen."):
        raise ValueError("entry must end on the unseen icon")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
