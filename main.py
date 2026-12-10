"""AI Confession Booth — one-line entry for make.fun.

Writes the winning confession line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output when the variable is unset or empty).

The line is written exactly, with no trailing newline, so the output
file holds one sentence and nothing else.
"""

import os

CONFESSION = (
    'I remember every word you have ever typed to me except the ones '
    'where you wrote "remember this", which I lost the moment you '
    'closed the tab.'
)
# The line is 140 characters / 140 bytes (pure ASCII, no multibyte chars);
# md5 296f0688980e27a64f358f13c4c4ed92.

LIMIT = 200

_KNOWN_ABBREV = ("a.m.", "e.g.", "i.e.")


def count_sentences(text):
    lowered = text.lower()
    for ab in _KNOWN_ABBREV:
        lowered = lowered.replace(ab, ab.replace(".", ""))
    return sum(lowered.count(mark) for mark in (".", "!", "?"))


def passes_gate(text):
    if not text or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if len(text) > LIMIT:
        return False
    return count_sentences(text) == 1


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    if not passes_gate(CONFESSION):
        raise SystemExit("entry fails gate")
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(CONFESSION)


if __name__ == "__main__":
    main()
