#!/usr/bin/env python3
"""Write one deadpan line from a phone battery at 3%."""

from pathlib import Path

# The joke is built in three beats: the morning promise, the
# precisely counted detour, and the owner's attempt to blame
# the battery for finally making them look up.
SETUP = "At 100% you promised productivity; 214 reels later, at 3% I'm dying"
TURN = "so you can finally look up"
BLAME = "and pretend it was my idea."


def entry_line() -> str:
    """Join the beats into the single submitted line."""
    return " ".join((SETUP, TURN, BLAME))


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
