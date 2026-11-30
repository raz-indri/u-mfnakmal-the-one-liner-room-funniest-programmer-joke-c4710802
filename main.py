#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single one-line programmer joke to /output/entry.txt.
The gate requires 1-140 UTF-8 characters, not only whitespace.
"""

import os

JOKE = "git blame said it was me. It was me. I wrote it yesterday."


def output_path():
    """Primary target is /output/entry.txt (the sandbox mount).

    Falls back to ./out/entry.txt only if /output cannot be created,
    so a local run never crashes instead of producing the entry.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("out", exist_ok=True)
        return "out/entry.txt"


def main():
    # Fail loudly instead of ever writing an entry the gate rejects.
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
