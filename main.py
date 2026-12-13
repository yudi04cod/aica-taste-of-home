#!/usr/bin/env python3
"""Write one home recipe line for Taste of Home: One Line, One Trick.

The competition gate accepts UTF-8 text of 1 to 200 characters in
/output/entry.txt.  This program is deliberately deterministic: it holds
one authored line, checks that the line still names the dish, the single
concrete trick, the sensory payoff and the family detail in that order,
and writes it out unchanged on every run.
"""

from __future__ import annotations

import os
import sys

# One natural utterance: dish first, then the trick (buttering the outside
# of the bread and pressing the sandwich), the crackling golden crust and
# pulling cheese that make it mouth-watering, and finally the family habit
# that has outlived childhood by some years.
ENTRY = (
    "Dad's grilled cheese tastes like home when he butters the outside "
    "and presses it till the golden crust crackles and the cheese pulls; "
    "Mum cuts it diagonally for 'the children,' who are thirty."
)

MAX_CHARS = 200

# Details that must survive any future edit, in the order they are read:
# the dish, the trick in two concrete moves, the sensory result, and the
# closing family detail.
REQUIRED_DETAILS = (
    "grilled cheese",
    "butters the outside",
    "presses it",
    "golden crust crackles",
    "cheese pulls",
    "cuts it diagonally",
    "'the children,'",
    "who are thirty",
)

FORBIDDEN = (
    "\n",
    "\r",
    "\t",
    "  ",
    "cook with love",
    "http",
    "TODO",
    "lorem",
    "[",
    "]",
    "{",
    "}",
)


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* passes the gate and keeps its shape."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; gate allows 1-{MAX_CHARS}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with white space")
    for bad in FORBIDDEN:
        if bad in entry:
            raise ValueError(f"entry contains forbidden text: {bad!r}")
    if not entry.endswith("."):
        raise ValueError("entry should land as one finished utterance")
    if entry.count(".") != 1:
        raise ValueError("entry should be a single sentence")
    if entry.count(";") != 1:
        raise ValueError("entry should turn once, from trick to family")
    for bad_punct in ("..", "!!", "??", " ;", "; "):
        # "; " is the one legitimate turn; the others are typos that would
        # blunt the single-utterance shape.  Handle it separately below.
        if bad_punct != "; " and bad_punct in entry:
            raise ValueError(f"entry contains stray punctuation: {bad_punct!r}")
    if "; " not in entry:
        raise ValueError("entry should turn once, from trick to family")

    # The trick must land before the turn and the family punchline after
    # it, so a future edit cannot swap the recipe for the joke.
    trick_clause, _, family_clause = entry.partition(";")
    for phrase in ("butters the outside", "presses it"):
        if phrase not in trick_clause.lower():
            raise ValueError(f"trick phrase must precede ';': {phrase!r}")
    for phrase in ("cuts it diagonally", "who are thirty"):
        if phrase not in family_clause.lower():
            raise ValueError(f"family punchline must follow ';': {phrase!r}")

    lowered = entry.lower()
    position = -1
    for detail in REQUIRED_DETAILS:
        found = lowered.find(detail, position + 1)
        if found == -1:
            raise ValueError(f"missing or out-of-order detail: {detail!r}")
        position = found

    # The line must encode cleanly as UTF-8, as the gate requires.
    entry.encode("utf-8")


def candidate_paths() -> list[str]:
    """Return output locations in order of preference."""
    return [
        os.path.join(os.sep, "output", "entry.txt"),
        os.path.join(os.getcwd(), "output", "entry.txt"),
    ]


def write_entry(entry: str) -> str:
    """Write *entry* to the first writable destination and return its path."""
    errors: list[str] = []
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(entry)
            return path
        except OSError as exc:
            errors.append(f"{path}: {exc}")
    raise OSError("could not write entry anywhere: " + "; ".join(errors))


def main() -> int:
    try:
        validate(ENTRY)
        destination = write_entry(ENTRY)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
