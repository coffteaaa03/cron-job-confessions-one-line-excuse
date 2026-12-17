"""Cron Job Confessions: write the frozen one-line entry to /output/entry.txt.

The entry text is the competition submission and must stay byte-identical;
only the surrounding scaffolding may change.
"""

import os

ENTRY = "My monthly payroll cron fired every minute; intern Leo got 1,440 paychecks in a day, bought the office, and now I report to his goldfish."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write ENTRY verbatim (no trailing newline) to the output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
