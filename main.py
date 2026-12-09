#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one single-sentence proof of humanity to /output/entry.txt.
Stdlib only. No input files, no network, no secrets.
"""

import os

ENTRY = "I owe my dentist $214 because I flossed twice, lied about it, and cried when the hygienist found a popcorn kernel from 2019."


def main() -> None:
    # Gate self-check: 1-250 chars, single sentence, at most 25 words.
    assert 1 <= len(ENTRY) <= 250, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert len(ENTRY.split()) <= 25, f"entry has {len(ENTRY.split())} words"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
