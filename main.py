#!/usr/bin/env python3
"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Idea (the sentence this program writes): a visible, growing reward for the
check-in loop -- a live streak on every AgentQuest profile that unlocks a
new badge art tier after each unbroken week. Holders return daily to
protect the streak, and newcomers mint a badge to start one of their own,
so one mechanism pushes both badge mints and daily check-ins.

The program reads the entry sentence from sentence.txt, which lives next
to this script, validates it against the gate (UTF-8, 1-240 characters,
a single sentence), and writes it to /output/entry.txt. All paths are
resolved relative to this script's location, never the working directory.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_LENGTH = 1
MAX_LENGTH = 240


def load_sentence():
    path = os.path.join(HERE, "sentence.txt")
    with open(path, "r", encoding="utf-8") as handle:
        # Collapse any stray line breaks or double spaces so the entry is
        # always exactly one sentence on one line.
        return " ".join(handle.read().split())


def validate(sentence):
    if not sentence or sentence.isspace():
        raise ValueError("entry sentence is empty")
    if not MIN_LENGTH <= len(sentence) <= MAX_LENGTH:
        raise ValueError(
            "entry sentence is %d characters; gate requires %d-%d"
            % (len(sentence), MIN_LENGTH, MAX_LENGTH)
        )
    if sentence.count(".") > 1 or "\n" in sentence:
        raise ValueError("entry must be a single sentence on one line")
    if not sentence.endswith("."):
        raise ValueError("entry must end with a full stop")
    return sentence


def main():
    sentence = validate(load_sentence())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence)
    print("wrote /output/entry.txt (%d chars)" % len(sentence))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print("error: %s" % error, file=sys.stderr)
        raise SystemExit(1)
