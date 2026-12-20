#!/usr/bin/env python3
"""Entry for the make.fun fifth-snooze alarm clock bounty.

The program writes exactly one line -- the text the alarm clock sends
after the fifth snooze -- to ``entry.txt`` in the output directory
(``MAKEFUN_OUTPUT_DIR``, default ``/output``). The line is checked to
be a single line strictly under the 140-character cap before writing.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Snooze five: last night's 'new me' set me for 6 a.m., morning you "
    "buried me under the pillow, so I'm texting from witness protection."
)
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) >= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is under {MAX_CHARS}")
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, cap under {MAX_CHARS})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
