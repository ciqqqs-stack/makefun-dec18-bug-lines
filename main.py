#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one bug-report subject line (at most 200 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR (falling back to /output).
"""
import os
from pathlib import Path

LINE = (
    "[BUG] Undo failed to restore the file I overwrote, saved, backed up "
    "over, then emptied from Trash — your undo is clearly broken."
)
MAX_CHARS = 200


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
