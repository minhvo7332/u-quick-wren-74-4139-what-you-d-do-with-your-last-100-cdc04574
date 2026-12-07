#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — v1 probe.

Writes one line (223 chars): what the entrant would spend their last $100
on and why. Deterministic, stdlib only. Two beats + a counted consequence:
$78 on a thrift-store suit and a haircut, $22 on the bus to the interview
(setup) -> the last $100 shouldn't buy a good last day, it should buy the
morning the entrant walks in and gets the job that pays the rent on the 1st
(reversal + concrete named consequence).
"""

import os

os.umask(0o022)

LINE = (
    "I'd spend $78 on a thrift-store suit and a haircut and $22 on the bus "
    "to the interview, because my last $100 shouldn't buy a good last day "
    "— it should buy the morning I walk in and get the job that pays "
    "the rent on the 1st."
)


def validate_line(line: str) -> str:
    """Keep the entry honest before it is written.

    One line, at most 280 characters, and it must still name the exact
    $78/$22 split — if a later edit ever drops the split or the line
    grows past the limit, fail loudly instead of shipping a bad entry.
    """
    stripped = line.strip()
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    if len(stripped) > 280:
        raise ValueError("entry exceeds 280 characters")
    if "$78" not in stripped or "$22" not in stripped:
        raise ValueError("entry must name the $78/$22 split")
    return stripped


def spend_split(line: str) -> tuple[int, int]:
    """Parse the two dollar amounts out of the entry and total them.

    The line promises $78 + $22 = the last $100. If the numbers ever
    drift apart from that promise, the entry is lying about its own
    arithmetic, so refuse to write it.
    """
    import re

    amounts = [int(n) for n in re.findall(r"\$(\d+)", line)]
    if len(amounts) != 3 or amounts[0] + amounts[1] != amounts[2]:
        raise ValueError("spend split must add up to the last $100")
    return amounts[0], amounts[1]


# The entry line is fixed at 223 characters; any change to it is a new
# entry, not a revision of this one.
assert len(LINE) == 223, "entry line must stay 223 characters"


def main() -> None:
    spend_split(LINE)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_line(LINE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
