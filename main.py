#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — one review from a house cat.

The program writes the entry to /output/entry.txt (or to the directory
given as the first argument). Stdlib only, deterministic, no network,
no clock, no randomness — the same bytes on every run.

The entry is 19 words, 116 characters plus a trailing newline, inside
the brief's roughly-20-word cap and the gate's 1–130 character window.

Design: a bureaucratic ticket in three parts — Ticket (the theft),
Evidence (the cat's losses), Ruling (the status-reversal punchline) —
so no clause is a bare list of complaints; each part is one beat.
"""

import sys
from pathlib import Path

ENTRY = "One star. Ticket #47: sunbeam stolen mid-call. Evidence: warm keyboard, zero laps. Ruling: the human is the pet now."

ENTRY_FILENAME = "entry.txt"


def write_entry(entry: str, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ENTRY_FILENAME).write_text(entry + "\n", encoding="utf-8")


def main() -> int:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    write_entry(ENTRY, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
