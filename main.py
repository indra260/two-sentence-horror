"""Two-Sentence Horror — make.fun entry.

The program writes a horror story of exactly two sentences to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable
is set, for local testing).

Python 3 standard library only. Deterministic: the same text is written
on every run. No network access, no randomness, no environment reads
other than the output-directory override.
"""

import os
import re
import sys

ENTRY_TEXT = (
    "The baby monitor has played lullabies to an empty crib for three "
    "nights, and my daughter swears she never switched it on. Tonight "
    "it stopped \u2014 because whatever is in the nursery has finally "
    "learned the words."
)

MAX_CHARS = 400
SENTENCE_COUNT = 2


def count_sentences(text: str) -> int:
    parts = [part for part in re.split(r"[.!?]+", text.strip()) if part.strip()]
    return len(parts)


def main() -> int:
    text = ENTRY_TEXT
    if not text or not text.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS}-character limit",
            file=sys.stderr,
        )
        return 1
    sentences = count_sentences(text)
    if sentences != SENTENCE_COUNT:
        print(
            f"error: entry has {sentences} sentences, expected "
            f"{SENTENCE_COUNT}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single block of text", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if not text.endswith((".", "!", "?")):
        print("error: entry must end with sentence punctuation", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters ({sentences} sentences) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
