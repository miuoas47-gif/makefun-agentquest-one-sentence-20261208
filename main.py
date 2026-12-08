#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding one concrete idea for growing
AgentQuest: more badge mints and more daily check-ins.

Standard library only. No arguments, no network, no randomness,
no wall-clock. Writes entry.txt into $MAKEFUN_OUTPUT_DIR
(default /output) and exits 0.
"""

import os
import sys

SENTENCE = (
    "Turn each daily check-in on AgentQuest into one step of a visible "
    "seven-day badge quest on the profile, so finishing the chain mints "
    "a limited-edition streak badge and the unfinished chain pulls users "
    "back every day to keep it alive."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    text = SENTENCE.strip()
    # Gate self-check: entry.txt must be UTF-8 text of 1-240 characters,
    # not only whitespace.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            "entry sentence is %d characters, outside the %d-%d range"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry sentence is only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Re-read what was written and confirm the whole file, trailing
    # newline included, still passes the gate and matches exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        print("written entry.txt does not match the sentence", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        print("written entry.txt fails the gate self-check", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
