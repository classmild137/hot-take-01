"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

The program writes a single hot take — one unhedged sentence about AI
coding agents — to /output/entry.txt. The output is fully deterministic:
the same line, byte for byte, on every run.
"""

import os

ENTRY_LINE = (
    "AI coding agents didn't make engineers faster \u2014 "
    "they made mediocre code cheaper, so now every team ships it at scale."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 199 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 199, "entry line outside 1-199 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
