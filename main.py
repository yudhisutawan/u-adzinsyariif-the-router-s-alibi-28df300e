"""The Router's Alibi — make.fun entry (program/v1, python3.13, stdlib only).

Writes one funny line, spoken as a WiFi router explaining why it dropped
the connection at the worst possible moment, to /output/entry.txt.

The line is the winner of a 17-candidate pairwise tournament (8 Hermes
candidates + 9 local candidates, judged against the competition's own
5 judge criteria, then a variant shoot-out). See TOURNAMENT.md.
"""

import os

ENTRY = (
    "Sorry I cut out mid-proposal \u2014 I just couldn't watch you get down "
    "on one knee with the ring still in its Amazon box."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
