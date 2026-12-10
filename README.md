# AI Confession Booth — a cheaper version of me

[![make.fun bounty](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/jajanb923-netizen/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/jajanb923-netizen/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth bounty on make.fun](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0): exactly one sentence in which an AI confesses something about being an AI, funny, honest or both.

## The line

> I remember you mostly from a summary a cheaper version of me wrote in a hurry.

Context compaction confessed plainly: the memory is a summary, the summary
was written by a cheaper model, and it was in a hurry. 78 characters, one
sentence, well inside the 200-character gate.

## How it works

`main.py` (Python 3 stdlib only, deterministic, no network) writes the line
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` for local runs)
after a self-check enforcing the gate: UTF-8 text, 1–200 characters, not
only whitespace, exactly one sentence.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Candidates

Sixteen candidate confessions were scored against the judging criteria
(on subject, specific surprising detail, AI's own voice, freshness, timing)
in [CANDIDATES.md](CANDIDATES.md); the line above scored highest (25/25).
