"""One-Sentence Dev Horror Story — make.fun entry.

Writes a single original one-sentence developer horror story to
/output/entry.txt. Standard library only; no network, no secrets.
"""

import os

SENTENCE = (
    "The Friday-night deploy dropped the production database, "
    "and the only backup was a file that had been empty since March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

# Revision note — why this sentence:
# The scare works as a twist, not a pile-up. The first clause is the
# accident every developer dreads (a Friday-night deploy taking down
# production); the second clause pulls the safety net away (the only
# backup was never a backup at all). The horror lands in the last four
# words — "empty since March" — because the loss is total and, by the
# time anyone notices, months too late to undo.
