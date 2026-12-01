#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-line apology to /output/entry.txt.
Pure stdlib, deterministic: the same bytes on every run.
"""

import os

# Revised: "perched ... daring me" is tighter and more feline than
# "balanced ... like a dare" — the mug becomes the dare itself, the cat
# only answers it, and the punch ("helped it drink") still lands last.
LINE = "Sorry about the coffee \u2014 the mug was perched on the desk edge daring me, and your keyboard looked thirsty, so I helped it drink."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
