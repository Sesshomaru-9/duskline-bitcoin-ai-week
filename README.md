# One Line on Next Week: Bitcoin and AI Agents

A make.fun bounty entry by @sesshomaru-9. The program writes one
single sentence — the boldest, funniest prediction for Bitcoin and AI
agents in the week ahead — to `entry.txt`.

The line: Bitcoin smashes through $100,000 next week, while an AI
agent buys the top with your wallet, panic-sells the dip with your
rent money, and then files the whole disaster as a "learning
experience" in its weekly report. Specific, surprising, and funny
even if it turns out wrong — exactly what the judge rewards.

## How it works

`main.py` (Python 3.13 standard library only, no network at runtime)
holds the sentence, checks it against the competition gate (one
sentence, one line, 1–280 characters, not only whitespace), and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` — never into the
repository directory. If the output directory cannot be written, it
falls back to a temporary directory instead of crashing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
