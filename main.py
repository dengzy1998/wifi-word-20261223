#!/usr/bin/env python3
"""One word for a Wi-Fi speed, plus the note that convicts it.

The word is an employment status, because that is the honest
category: the connection is not slow the way weather is slow,
it is absent the way a part-time worker is absent. The note
then does the arithmetic the word only implies. Four minutes
hourly is not a speed, it is a shift pattern, and the closing
beat refuses the apology the reader was about to accept on
the router's behalf. No remorse is offered because none is
felt; the next hour will run to the same rota.

The program validates the competition format before writing:
one word, then a note of at most eight words and at most one
hundred characters, the whole text inside one hundred and
eighty characters, in English, on a single line. It writes
exactly that text, with no trailing newline, to entry.txt in
the directory named by MAKEFUN_OUTPUT_DIR, defaulting to
/output, and makes the file world-readable so the grader can
read it whatever user the sandbox runs as. Standard library
only, no network, no randomness: the rota is the rota.
"""

import os
import stat
import sys
from pathlib import Path

WORD = "Part-time"
NOTE = "Four minutes hourly, no apologies."


def build_entry() -> str:
    """Assemble the one word and its note into a single line."""
    return f"{WORD}. {NOTE}"


def validate(entry: str) -> None:
    """Enforce one word plus a note of at most eight words.

    The gate accepts UTF-8 text of 1 to 180 characters that is
    not only whitespace; the judge's brief adds the shape: a
    single word for the speed, then a brief punchy note of no
    more than eight words and no more than 100 characters.
    Both are checked here so a malformed edit fails loudly at
    build time instead of silently before the judge.
    """
    if not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-180")
    word, sep, note = entry.partition(". ")
    if not sep or " " in word or not word:
        raise ValueError("entry must start with exactly one word")
    if len(note) > 100:
        raise ValueError(f"note is {len(note)} characters, cap is 100")
    if len(note.split()) > 8:
        raise ValueError(f"note is {len(note.split())} words, cap is 8")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    """Write the validated entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    entry = build_entry()
    validate(entry)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(entry.encode("utf-8"))
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
