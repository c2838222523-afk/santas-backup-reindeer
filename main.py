#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest (make.fun).

v1 draft. Candidates considered: On-Call (schedule joke), Overtime,
Recalculating (GPS joke), Spare (only remembered when something pops),
Probation (permanent trial period). First draft goes with On-Call:
one night of work a year, a full year of complaining about it.
"""

import os

ENTRY = "Meet On-Call, Santa's backup reindeer: he works one night a year and complains about it for the other 364."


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
