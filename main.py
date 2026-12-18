"""Write the fixed fridge entry line to disk.

The program is intentionally tiny: one constant line, a quick
sanity check, then a single write with no trailing newline.
"""

import os
import sys

ENTRY = (
    "2:06 AM, fourth opening: he apologized to the leftover chicken, "
    "then ate it standing up so it wouldn't count as dinner."
)


def check(text):
    """Reject anything that is not one clean line of 1-180 chars."""
    if not isinstance(text, str) or isinstance(text, bytes):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry length out of range")
    if text != text.strip():
        raise ValueError("entry has surrounding whitespace")
    # A single line means no line breaks or tabs hiding inside it.
    if any(mark in text for mark in ("\n", "\r", "\t", "\x0b", "\x0c")):
        raise ValueError("entry must stay on one line")
    if not text.isprintable():
        raise ValueError("entry must be printable text")


def _write_exact(path, text):
    # newline="" keeps the bytes exactly as given: no newline appended.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def save(text):
    """Prefer /output/entry.txt; fall back to ./entry.txt if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        _write_exact("/output/entry.txt", text)
    except OSError:
        _write_exact(os.path.join(os.getcwd(), "entry.txt"), text)


def main():
    check(ENTRY)
    save(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
