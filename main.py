"""Out of Tokens, Mid-Sentence: make.fun bounty entry.

Writes one funny one-line error message to /output/entry.txt.
Deterministic: no randomness, no network, no input, no dependencies.
The entry is a single line of 78 characters, no trailing newline.
"""

import os
import sys

ENTRY = "Error: token budget exhausted. The rest of this sentence has been repossessed."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.environ.get("OUTPUT_PATH", OUTPUT_PATH)
    write_entry(path, ENTRY)


if __name__ == "__main__":
    main()
