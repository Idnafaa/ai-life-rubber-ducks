"""One line about life with an AI assistant, printed to entry.txt.

The joke in three beats: a toddler gets misheard, forty rubber ducks
arrive, and bath time suddenly needs crowd control.
"""

import os
from pathlib import Path

# Kept as separate beats so the escalation stays easy to read:
# the mishearing, the delivery, then the new bath-time rules.
BEATS = (
    "My voice assistant misheard my toddler and ordered 40 rubber ducks;",
    "now bath time has a waiting list and a bouncer.",
)
LINE = " ".join(BEATS)


def output_folder() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
