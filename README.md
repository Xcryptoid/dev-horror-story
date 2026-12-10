# The One-Sentence Dev Horror Story

[![Competition](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Xcryptoid/dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Xcryptoid/dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for the make.fun competition **The One-Sentence Dev Horror Story**
($2, top 3). One original horror story for developers, told in exactly
one sentence of 120 characters.

## The story

> The Friday-night deploy dropped the production database, and the only
> backup was a file that had been empty since March.

Two classic developer nightmares in one sentence — a Friday-night deploy
gone wrong, and a database with no backup — landing on the chilling
realisation that the safety net never existed at all.

## How it works

`main.py` (Python standard library only) writes the sentence to
`/output/entry.txt`. It prints nothing to stdout as the entry; the file
is the entry.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
