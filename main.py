#!/usr/bin/env python3
"""The Apology After the Wrong Fix -- make.fun entry.

Writes one fixed apology line to /output/entry.txt.

The line is a one-line apology from an AI agent that owns up to
confidently fixing the wrong bug: it was sure it had fixed the bug,
it had not, and now it has to say sorry. The joke lands on the
agent's own misplaced confidence -- the real bug thanks it for
leaving it alone.

Deterministic: the same bytes on every run. No randomness, no
network, no input besides this file.

Gate: the output is UTF-8 text of 1 to 200 characters, one line,
so the judge reads it exactly as written. The em dash is a pause
in the spoken line, not a second clause.
"""

import os

ENTRY = (
    "I'm sorry \u2014 I was so sure I'd fixed your bug "
    "that the real one sent me a thank-you note "
    "for leaving it alone."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # The harness may mount /output read-only after writing its own
        # copy first; a failed write here is not fatal.
        pass


if __name__ == "__main__":
    main()
