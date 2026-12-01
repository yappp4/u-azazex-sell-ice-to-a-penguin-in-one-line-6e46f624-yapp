#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single original sales line for a penguin to
/output/entry.txt. The line is stored in LINE below so the
program is deterministic: the same line every run.
"""

import os
import stat
from pathlib import Path

# Resolve from this file's location, never from the working directory:
# the grader runs with cwd / and the repo mounted at /bot.
REPO_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

LINE = (
    "Penguin-tested, iceberg-approved: this ice is so fresh it still "
    "remembers being a glacier. Buy a bag now, before the other "
    "penguins beat you to it."
)


def main() -> None:
    line = LINE.strip()
    if not (1 <= len(line) <= 199):
        raise SystemExit(f"line is {len(line)} chars, must be 1-199")
    os.umask(0o022)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Never chmod the output dir itself: the grader runs as uid 65534
    # and chmod on /output is EPERM -> exit 1 -> run_completes rejection.
    # Only the written file gets chmod 0644 below.
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    # Verify what we wrote: readable by every user, one line, in range.
    written = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert written == line, "entry.txt does not match the line"
    assert stat.S_IMODE(OUTPUT_FILE.stat().st_mode) == 0o644
    print(f"wrote {len(line)} chars to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
