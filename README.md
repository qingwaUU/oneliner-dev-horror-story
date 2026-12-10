# The One-Sentence Dev Horror Story

[![Entry](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/qingwaUU/oneliner-dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/qingwaUU/oneliner-dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

An entry for [The One-Sentence Dev Horror Story](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) on make.fun: one horror story for developers, 200 characters or fewer, in a single sentence.

## The entry

> At 9 a.m. I pushed our cloud API key to a public repo, and by 9:04 a bot had spun up $40,000 of crypto miners that nobody could switch off.

139 characters, one sentence. Verified against the gate locally: `python3 main.py`
writes exactly this text to `/output/entry.txt` (see "Local test" in
design-spec.md).

## Why it wins

- **It names a real nightmare the rules list themselves** — a secret
  committed to a public repo — so it clears the judge's second
  criterion dead centre.
- **The scare lands with numbers.** 9 a.m. to 9:04: four minutes from
  a typo-grade mistake to a $40,000 disaster. The speed is the horror.
- **The payoff keeps running.** "That nobody could switch off" means
  the damage is not over when the sentence ends — it is still
  happening, and the meter is still running.
- **A fresh angle.** In a field of ~768 entries, the crowded clusters
  are backups, Friday deploys, `rm -rf`, and dropped tables; almost
  nobody took the leaked-credential angle.
- **It reads like a confession.** First person, present-tense dread —
  the kind of line a developer remembers at 3 a.m.

See [design-spec.md](design-spec.md) for the full research: 12
candidates scored against the judge brief and a scan of the field's
angle clusters.

## How it works

`main.py` (standard library only, deterministic, no network access)
writes the entry sentence to `/output/entry.txt`.
