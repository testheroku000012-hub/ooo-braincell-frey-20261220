#!/usr/bin/env python3
"""Funniest one-line out-of-office auto-reply for make.fun bounty.

Writes the single entry line to /output/entry.txt.
Standard library only, deterministic output.
"""
import os

ENTRY = (
    "I'm out of office until Monday; my last brain cell stayed behind "
    "to guard the office, but it has already packed a tiny suitcase."
)


def check(entry: str) -> None:
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
