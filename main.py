#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes the entry's single line to /output/entry.txt.
Deterministic: the same line on every run. Standard library only.
"""

import os

LINE = (
    "The build is still red at midnight because I fixed the flaky test "
    "\u2014 it now fails reliably, on schedule, every single time."
)


def main() -> None:
    # The gate accepts 1-180 characters of UTF-8 text; stay inside it.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 1-180"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
