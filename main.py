#!/usr/bin/env python3
"""Writes the competition artifact (entry.txt) to the output directory.

Deterministic: the roast is read from the entry.txt beside this file and
written verbatim, so every run produces byte-identical output.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    # The roast lives in entry.txt so the output is pure data, never generated.
    with open(os.path.join(HERE, "entry.txt"), "rb") as f:
        data = f.read()

    # Mirror the gate: UTF-8, 1..200 chars, not whitespace-only. This fails
    # loudly in dev rather than shipping an entry the scorer would reject.
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 200 and text.strip(), "entry fails the gate"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
