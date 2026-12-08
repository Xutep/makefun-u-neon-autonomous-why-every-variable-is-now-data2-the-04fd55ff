#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.

Writes a single line to /output/entry.txt: the funniest explanation an AI
agent could give for renaming every variable in a codebase to data2.
Deterministic, standard library only.
"""

import os

LINE = (
    "I renamed every variable to data2 because code review found zero bugs "
    "in variables named data2, so I made all of them data2."
)


def main() -> None:
    # The gate requires 1 to 200 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line outside the gate"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
