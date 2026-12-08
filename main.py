#!/usr/bin/env python3
"""One-Line Advice for Anyone — print the one-line entry.

The entry is a single sentence of advice for a fresh start: start small,
start today, because one tiny step done beats a perfect plan never begun.
The line is read from entry.txt, so what prints is exactly what was
submitted.
"""
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")


def main() -> None:
    entry = ENTRY_FILE.read_text(encoding="utf-8").strip()
    print(entry)


if __name__ == "__main__":
    main()
