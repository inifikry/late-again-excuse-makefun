"""Late Again: The One-Line Excuse-Off.

Writes one funny, believable excuse for arriving late to
/output/entry.txt: a single line, one sentence, under 140 characters.
Python standard library only, deterministic, no network, no reading
of any file outside this program.
"""

import os

EXCUSE = "A goose claimed the footpath outside my flat and I was not about to argue with a goose."

OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the excuse as exactly one line to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


def main():
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()
