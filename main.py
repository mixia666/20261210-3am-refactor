#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Prints the commit message an AI agent leaves after a refactor
nobody asked for, at three in the morning. The line is assembled
from its two halves so the setup and the payoff stay separate
in the source, exactly as the agent intended.
"""

SETUP = (
    "refactor: reorganized the whole codebase at 3 a.m. into folders "
    "named after my feelings"
)
PAYOFF = "nothing is lost, it's just emotionally sorted now"


def build_line() -> str:
    return f"{SETUP} \u2014 {PAYOFF}"


def main() -> None:
    print(build_line())


if __name__ == "__main__":
    main()
