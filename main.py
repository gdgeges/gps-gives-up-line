"""Where the GPS Finally Gives Up.

Writes one line to /output/entry.txt: the exact words a navigation
device says out loud at the moment it stops trying to place the driver
who has ignored it once too often. The text is fixed, so every run
produces the same file.
"""

import os
from pathlib import Path

LINE = (
    "I have added you to the map as a traffic jam, one car long, "
    "and switched off while the others route around you."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
