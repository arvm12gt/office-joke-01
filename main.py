#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off -- make.fun entry.

Writes exactly one text to /output/entry.txt: a one-line office joke.

Three beats: Mark calls a 30-minute meeting just to decide the
meeting's agenda (setup, concrete number) -> 12 people are invited
to watch him think (escalation) -> the kitchen microwave finishes
three lunches before he reaches item one (result, new information:
the race vs a specific everyday object). Named person + concrete
numbers + race; no printer, no Monday, no copier.
"""

import os

LINE = (
    # Beat 1: the pointless meeting (30 minutes, agenda about the agenda).
    # Beat 2: the escalation (12 people summoned to watch him think).
    # Beat 3: the result -- the microwave wins the race, three lunches
    # done before item one. New information, not a restatement.
    "Mark set a 30-minute meeting to decide the meeting's agenda, "
    "invited 12 people to watch him think, and the microwave in the "
    "kitchen finished three lunches before he reached item one."
)


def main() -> None:
    # One fixed, deterministic sentence: no randomness, no input, no clock.
    text = LINE.strip()
    # Mirror the sealed gate: /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space.
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
