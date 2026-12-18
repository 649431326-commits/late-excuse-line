#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single one-line excuse (at most 160 characters) to
/output/entry.txt, as required by the make.fun bounty.
"""

import os

LINE = (
    "Sorry I'm late — the elevator got stuck, we formed a tenants' "
    "committee, and I couldn't leave until I'd been voted out as chair."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
