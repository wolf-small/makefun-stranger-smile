#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Deterministic: the same sentence, byte for byte, on every run.
"""

import os

SENTENCE = (
    "Your smile is doing unpaid overtime for everyone stuck behind you "
    "in this line, and honestly, it's the best part of my day so far."
)


def main():
    # The gate requires 1-280 characters, exactly one sentence.
    assert 1 <= len(SENTENCE) <= 280, "sentence out of gate range"
    assert SENTENCE.count(".") == 1, "must be exactly one sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
