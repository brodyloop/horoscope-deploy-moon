#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Bounty: u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7
Writes the horoscope line to /output/entry.txt (124 chars, limit 159).
"""

import os

LINE = "Your deployment window opens under a full moon: the rollback you fear is already scheduled, by you, in a meeting you forgot."

# The gate requires /output/entry.txt to be UTF-8 text of 1 to 159
# characters, not only white space — enforce it before writing.
assert 1 <= len(LINE) <= 159, "line must be 1-159 chars, got %d" % len(LINE)
assert LINE.strip(), "line must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
