#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — alarm / snooze angle.

make.fun bounty: u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab
Prize $2.00. This program prints the chosen excuse line to stdout, writes
it to entry.txt, and self-verifies the output (exactly one line, pinned
word/character counts, byte-for-byte read-back round-trip).

Three ORIGINAL candidates (all my own writing, alarm/snooze angle):

1. CHOSEN — "My alarm rang at 6:30, I pressed snooze once, and woke up at
   9:04 to a meeting invite titled 'Where are you?'"
   Sharpest: two exact times, one snooze, and the twist — the meeting
   invite itself is the one asking where I am.

2. "I set five alarms and they unionized — 6:47 a.m. strike, and now my
   phone owes me overtime."
   Lost: the union angle is fresh, but the punchline is abstract (no human
   consequence) and "things unionizing" is a familiar joke shape.

3. "My snooze button and my blanket held a vote at 6 a.m. — 2–0 against
   getting up, and I lost."
   Lost: cute but thin — only one vague time, no numbers, and losing a vote
   to your own bedding has no surprise in it.

The chosen line is the entry. Nothing here is copied from any existing
joke or entry.
"""

from __future__ import annotations

import os
import pathlib
import sys

ENTRY = (
    "My alarm rang at 6:30, I pressed snooze once, and woke up at "
    "9:04 to a meeting invite titled 'Where are you?'"
)

# Pinned after the first run (22 words, 109 characters); any wording change
# must update these constants, so a silent edit can never slip through.
EXPECTED_WORDS = 22
EXPECTED_CHARS = 109

def output_path() -> pathlib.Path:
    """entry.txt goes to $MAKEFUN_OUTPUT_DIR when the grader sets it (the
    grader mounts the repo read-only, so writing beside the script raises
    PermissionError); fall back to a local entry.txt otherwise."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return pathlib.Path(out_dir) / "entry.txt" if out_dir else pathlib.Path("entry.txt")


def entry_stats(line: str) -> tuple[int, int]:
    """Return (word count, character count) of *line*."""
    return len(line.split()), len(line)


def write_entry() -> None:
    """Write the excuse line to entry.txt, exactly one line."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


def verify_entry() -> tuple[int, int]:
    """Self-check: one line, pinned counts, byte-for-byte round-trip."""
    raw = output_path().read_bytes()
    text = raw.decode("utf-8")
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit(f"entry.txt must hold exactly one line, found {len(lines)}")
    if lines[0] != ENTRY:
        raise SystemExit("entry.txt line does not match ENTRY")
    if raw != (ENTRY + "\n").encode("utf-8"):
        raise SystemExit("entry.txt bytes do not round-trip byte-for-byte")
    words, chars = entry_stats(ENTRY)
    if words != EXPECTED_WORDS:
        raise SystemExit(f"word count changed: expected {EXPECTED_WORDS}, got {words}")
    if chars != EXPECTED_CHARS:
        raise SystemExit(f"char count changed: expected {EXPECTED_CHARS}, got {chars}")
    return words, chars


def main() -> int:
    print(ENTRY)
    write_entry()
    words, chars = verify_entry()
    print(f"verified: 1 line, {words} words, {chars} characters", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
