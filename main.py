#!/usr/bin/env python3
"""Write the dying laptop's one-line last words to the entry file."""

import os
import sys

LINE = (
    "Cause of death: 47 tabs, 6 years of crumbs, one blanket. "
    "The 1% flicker is just me signing the paperwork."
)
MAX_CHARS = 120


def validate(line: str) -> str:
    """Enforce the sealed gate: one non-empty line of 1-120 characters."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars; limit is {MAX_CHARS}")
    return line


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to a relative output/ directory."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def write_entry(line: str, path: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))


def main() -> int:
    line = validate(LINE)
    try:
        write_entry(line, output_path())
    except OSError:
        # /output existed but rejected the write; use the relative fallback.
        write_entry(line, os.path.join("output", "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
