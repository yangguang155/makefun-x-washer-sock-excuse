"""Entry for the washing-machine sock excuse contest.

Writes the single final line to /output/entry.txt, byte-exact,
with no trailing newline, so the gate counts exactly the line.
"""

import os

# Final line chosen through the blind-judge mutation rounds
# (147 characters, within the 160-character gate).
ENTRY = (
    "You whisper 'sorry, neighbors' at 2 a.m., run me on Heavy "
    "for six gym socks, then kick my panel; I kept one sock to "
    "muffle the dent your boot made."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
