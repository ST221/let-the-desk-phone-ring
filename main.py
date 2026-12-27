"""New Year's Day auto-reply: a phone number for people who will not wait.

The office is dark, the desk phone still works, and nobody is going to pick up.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280
OPENING = "I am out of the office for New Year's Day, "
CALL = ("cannot wait", "call my desk phone", "let it ring", "how alone you are")

REPLY = (
    "I am out of the office for New Year's Day, but if it truly cannot wait, "
    "call my desk phone and let it ring until you hear how alone you are."
)


def faults(reply):
    if not 0 < len(reply) <= MAX_CHARS:
        yield "too long for the auto-reply box"
    if not reply.startswith(OPENING):
        yield "does not open with who is away, and when"
    if sum(reply.count(mark) for mark in ".!?") != 1 or not reply.endswith("."):
        yield "must be one sentence"
    words = reply.split(" ")
    if any(word != word.strip() or not word for word in words):
        yield "one line, single spaces"
    if any(one == two for one, two in zip(words, words[1:])):
        yield "a word is repeated"
    if not reply.isascii():
        yield "old mail programs garble anything but plain characters"
    at = 0
    for step in CALL:
        at = reply.find(step, at)
        if at < 0:
            yield f"the call is missing a step: {step}"
            break
    if not reply.endswith(f"{CALL[-1]}."):
        yield "nothing comes after the silence"


def main():
    bad = list(faults(REPLY))
    if bad:
        sys.exit("; ".join(bad))
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(REPLY.encode("ascii"))


if __name__ == "__main__":
    main()
