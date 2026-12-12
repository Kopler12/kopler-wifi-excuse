#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one funny line, in the router's own voice, to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

LINE = (
    "That red blinking light wasn't an error \u2014 it was my resignation "
    "letter: 47 tabs, the neighbours streaming on my password, and you "
    "yanking my plug and calling it a 'restart.'"
)


def main() -> None:
    if not LINE.strip():
        raise SystemExit("invalid entry: blank")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("invalid entry: must be one line")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"invalid entry: {len(LINE)} characters, limit is 200")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
