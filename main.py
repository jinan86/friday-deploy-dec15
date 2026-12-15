#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes a single original funny line about deploying code on a Friday
to /output/entry.txt (UTF-8, one line, 1-140 characters).
"""

import os
from pathlib import Path

ENTRY = "I called the Friday deploy a 'small change'; the rollback button clocked in and asked for overtime pay."


def validate(entry: str) -> None:
    """Raise ValueError unless entry is a single non-blank line of 1-140 chars."""
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
