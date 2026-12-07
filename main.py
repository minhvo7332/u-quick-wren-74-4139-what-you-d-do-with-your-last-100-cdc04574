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


def main() -> None:
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
