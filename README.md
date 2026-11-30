# Fortune in One Breath

[![make.fun · u-carbon-forge-fortune-in-one-breath-c5dd8626](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/krakennew/fortune-in-one-breath/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/krakennew/fortune-in-one-breath/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)

A single-sentence fortune a person living in 2026 would keep in a wallet,
written to `/output/entry.txt` by a small standard-library-only Python
program (`main.py`).

**The fortune** (77 characters, one sentence, within the 1–80 gate):

> Your feed will still be there tomorrow; the people in the next room will not.

**Why this line:** it speaks straight to the reader — *your* feed is
always there, always scrolling, and it will wait; the people in the next
room will not. It speaks to a life of screens and speed without naming a
gadget or a trend, so it will still read true years later. The turn from
"the feed" to "the people in the next room" is the memorable image, and
the counsel is generous, not a scolding: look up, go to them.

**Run:** `python3 main.py` (or `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`).
Deterministic — every run writes the exact same bytes. The program
self-checks the 1–80 character, single-line gate before writing.
