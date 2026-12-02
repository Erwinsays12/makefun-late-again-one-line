"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single line (under 160 characters) to /output/entry.txt: the
funniest possible excuse for being late to work.

The line was chosen from a pool of 14 candidates by an internal
head-to-head tournament judged against the competition's published
judge brief (reads as a real excuse, lands its laugh in the words
themselves, keeps a straight face, uses a premise the rest of the
field is unlikely to use, stays tight). The champion:

    "A flock of pigeons held a union meeting on my windshield and
     I didn't want to cross a picket line."

One concrete scene (pigeons on the windshield) plus one twist (a
union meeting / picket line), told deadpan as something a person
would actually say to a boss. No alarm, no traffic, no dog.

The program is fully deterministic: it always writes this exact
line, so repeated runs produce byte-identical output.
"""

import os

EXCUSE = (
    "A flock of pigeons held a union meeting on my windshield "
    "and I didn't want to cross a picket line."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-159 characters of UTF-8 text, not only
    # whitespace. Guard the contract before writing anything.
    assert 1 <= len(EXCUSE) <= 159, f"entry length {len(EXCUSE)} out of range"
    assert EXCUSE.strip(), "entry must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)

    # Read back what we wrote: the graded artifact must be exactly
    # the champion line, byte for byte, on every run.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == EXCUSE, "round-trip mismatch in /output/entry.txt"


if __name__ == "__main__":
    main()
