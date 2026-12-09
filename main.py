#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes a single excuse for arriving late to /output/entry.txt.
The line twists the stock "stuck in traffic" excuse: the traffic is a
funeral procession, and the joke is that the driver could technically
have passed it -- doing so just felt socially impossible.
"""

import os

ENTRY = (
    "Sorry I'm late — I got stuck behind a funeral procession, "
    "and overtaking the hearse felt like a career-limiting move."
)


def check(line: str) -> None:
    """Enforce the gate: one sentence, 1-140 characters, not blank."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{ENTRY} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
