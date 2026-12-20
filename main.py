#!/usr/bin/env python3
"""Emit the houseplant's resignation, exactly one line of it.

Where the file lands is decided by the environment, never by
whichever directory the caller happens to be standing in:
MAKEFUN_OUTPUT_DIR wins, OUTPUT_DIR is the fallback, and /output
is where things go when neither variable is set.
"""

from os import environ
from pathlib import Path
import sys

# The plant is done negotiating. Sundays were the promise, the
# light was the hope, and both have been quietly withdrawn; what
# remains is a watering can that only shows up out of guilt,
# after the leaves have already folded in a small, theatrical faint.
ENTRY = (
    "Keep your Sundays — I've stopped reaching for the light and "
    "learned to live on guilt-water, which only comes when I faint."
)
MAX_CHARS = 160


def destination() -> Path:
    chosen = environ.get("MAKEFUN_OUTPUT_DIR") or environ.get("OUTPUT_DIR")
    return Path(chosen).expanduser() if chosen else Path("/output")


def checked(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the entry is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the entry spills past a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the entry runs to {len(cleaned)} characters")
    return cleaned


def main() -> int:
    try:
        line = checked(ENTRY)
    except ValueError as problem:
        print(f"refusing to write: {problem}", file=sys.stderr)
        return 1

    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    blob = f"{line}\n".encode("utf-8")
    target.write_bytes(blob)

    if target.read_bytes() != blob:
        print("refusing to trust a file that changed underfoot", file=sys.stderr)
        return 1
    print(f"{target} now holds the resignation ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
