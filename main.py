#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest (make.fun).

v2 revision: v1 named him On-Call and leaned on the obvious schedule
joke (one night of work, 364 days of complaining) -- funny, but the
first thing anyone would think of. Reworked around a status nobody
expects a reindeer to have: Probation. Two hundred Christmases of
backup duty and HR still calls him "the new guy" -- the name, the
timescale, and the punchline now land in one breath, and it is
shorter than v1.
"""

import os

ENTRY = "Meet Probation: after 200 Christmases as Santa's backup, HR still calls him 'the new guy.'"


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be at most 160"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
