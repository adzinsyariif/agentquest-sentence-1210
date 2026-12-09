#!/usr/bin/env python3
"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Reads the entry sentence from sentence.txt (resolved relative to this
script's location, never the working directory) and writes it to
/output/entry.txt.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    sentence_path = os.path.join(HERE, "sentence.txt")
    with open(sentence_path, "r", encoding="utf-8") as f:
        sentence = f.read().strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
