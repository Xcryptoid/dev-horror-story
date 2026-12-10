# One-Sentence Dev Horror Story

[![Competition](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Xcryptoid/dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Xcryptoid/dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

A make.fun free entry for "The One-Sentence Dev Horror Story" — one original one-sentence developer horror story, written to `/output/entry.txt` by a stdlib-only Python program.

## The sentence

> The Friday-night deploy dropped the production database, and the only backup was a file that had been empty since March.

120 characters, one sentence. It names two canonical developer nightmares from the competition brief — a Friday-night deploy and a database with no backup — and lands the scare as a twist: the safety net was never there at all.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (creating `/output` if needed). Standard library only; no network, no secrets.
