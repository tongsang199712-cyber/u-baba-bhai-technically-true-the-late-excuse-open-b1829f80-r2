#!/usr/bin/env python3
"""Too Polite to Leave — Technically True: The Late Excuse Open entry.

Deterministic: always writes the same technically-true late excuse.
Default output is /output/entry.txt; argv[1] overrides the path for testing.
"""
import os
import sys

TEXT = "Sorry I'm late — I arrived on time for the wrong meeting and stayed 20 minutes, because walking out felt ruder than walking in late."


def main() -> None:
    assert 1 <= len(TEXT) <= 180, f"entry length {len(TEXT)} out of range 1-180"
    assert TEXT.strip(), "entry must be non-whitespace"
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
