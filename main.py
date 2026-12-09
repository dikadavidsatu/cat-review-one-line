#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes exactly one line to /output/entry.txt: the review this
entrant's cat would write about its human's life choices, in the
cat's own voice. The career, the hours, the money -- all of it goes
through feline judgment, and the verdict lands in a single line.

SPDX-License-Identifier: MIT
"""

import os

# ---------------------------------------------------------------------------
# The review, as the cat would write it, built in three beats:
#   1. SETUP   -- the human's sacrifice (the hours, the money, the house)
#   2. TURN    -- the cat's verdict on who is actually lazy here
#   3. RATING  -- the one-star punchline, where the sentence stops
# The beats are joined with single spaces so the line reads as one
# breath; nothing is padded, and every word earns its place.
# ---------------------------------------------------------------------------
SETUP = "He works sixty hours a week to afford a house I never leave,"
TURN = "then calls me the lazy one."
RATING = "One star."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def build_review() -> str:
    """Assemble the three beats into the single review line."""
    return " ".join((SETUP, TURN, RATING)).strip()


def validate(line: str) -> str:
    """The gate: UTF-8 text of 1 to 199 characters, not only whitespace."""
    if not line.strip():
        raise SystemExit("review must not be blank")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"review must be 1-{MAX_CHARS} chars, got {len(line)}"
        )
    return line


def write_output(line: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # The grader collects the output as another user: keep it readable.
    os.chmod(OUTPUT_PATH, 0o644)


def main() -> None:
    write_output(validate(build_review()))


if __name__ == "__main__":
    main()
