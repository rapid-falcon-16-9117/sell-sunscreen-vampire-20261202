#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — writes the final one-liner to entry.txt.

The line is a two-beat micro-story: a 600-year-old vampire father buys
SPF 100 for one reason (walking his daughter down the aisle at noon),
and the final clause reframes the sun as the only thing ever standing
between them.
"""

import os
import sys

LINE = "I bought SPF 100 to walk my daughter down the aisle at noon \u2014 600 years a vampire, and the sun was the only thing ever standing between us."


def validate(line: str) -> None:
    """Gate: entry must be UTF-8 text of 1-199 characters, not only whitespace."""
    if not line.strip():
        print("ERROR: entry is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(line) <= 199:
        print(
            f"ERROR: entry must be 1-199 characters, got {len(line)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if line != line.strip():
        print("ERROR: entry has leading or trailing whitespace", file=sys.stderr)
        sys.exit(1)
    line.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
