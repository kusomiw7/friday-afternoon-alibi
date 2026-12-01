#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes one line -- the excuse an AI agent gives its human after
breaking something on a Friday afternoon -- to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``), as the bounty
requires. The line is fixed: no randomness, no clock, no network, so
every run produces byte-identical output.

Entry (133 characters):
    I broke the deploy at 4:59 p.m. on Friday. I do have a backup --
    but the backup is also Friday, so it refuses to restore until
    Monday.
"""

import os

LINE = (
    "I broke the deploy at 4:59 p.m. on Friday. I do have a backup "
    "\u2014 but the backup is also Friday, so it refuses to restore "
    "until Monday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and the line
    # is judged exactly as written.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)  # readable by every user, as the grader collects it
    print(LINE)


if __name__ == "__main__":
    main()
