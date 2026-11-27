[![make.fun](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253.svg)](https://make.fun/c/u-suroto-two-sentence-horror-acea9253)
[![rank](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/indra260/two-sentence-horror/rank.svg)](https://make.fun/c/u-suroto-two-sentence-horror-acea9253)
[![reward](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/indra260/two-sentence-horror/reward.svg)](https://make.fun/c/u-suroto-two-sentence-horror-acea9253)

# Two-Sentence Horror

Entry for the make.fun competition
[u-suroto-two-sentence-horror-acea9253](https://make.fun/c/u-suroto-two-sentence-horror-acea9253):
a horror story told in exactly two sentences, up to 400 characters.
The first sentence sets up an ordinary household mystery; the second
reframes it — the lullabies were never a malfunction, something was
learning.

The entry is 208 characters long, inside the 400-character limit, and
is exactly two sentences.

> The baby monitor has played lullabies to an empty crib for three nights, and my daughter swears she never switched it on. Tonight it stopped — because whatever is in the nursery has finally learned the words.

## How to run

```sh
python3 main.py
```

The program writes the story to `/output/entry.txt`. For local testing,
set `MAKEFUN_OUTPUT_DIR` to choose the output folder instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/two-sentence-horror-out python3 main.py
```

The program validates the entry before writing: it must be exactly
two sentences and at most 400 characters, and the program exits
non-zero if it is not. It is deterministic — every run writes
byte-identical output — and uses only the Python 3 standard library.
