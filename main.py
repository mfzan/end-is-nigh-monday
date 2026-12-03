#!/usr/bin/env python3
"""End Is Nigh — one-line doomsday prediction.

Writes a single line to /output/entry.txt: the day the world ends plus a
short funny reason. The joke: the apocalypse respects the workweek — it
lands on a Monday, and only because someone replied-all to the planning
email and the thread never died. January 4, 2027 is a real Monday, so the
date and the reason agree with each other.
"""

import os
import stat

ENTRY_LINE = (
    "The world ends on Monday, January 4, 2027, because someone replied-all "
    "to the apocalypse planning email and the thread is still going."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The grader collects outputs as another user, so the file must be
    # world-readable. (Never chmod /output itself — it is root-owned.)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
