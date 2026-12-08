# Locking the Hook, Captions & Retention for AI Shorts

[![make.fun badge][bounty-badge]][bounty-page]
[![rank badge][rank-badge]][bounty-page]
[![reward badge][reward-badge]][bounty-page]

[bounty-badge]: https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg
[rank-badge]: https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/4orky/best-ai-shorts-formula/rank.svg
[reward-badge]: https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/4orky/best-ai-shorts-formula/reward.svg
[bounty-page]: https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703

A submission to the make.fun bounty
[Best AI Shorts Formula — Lock Hook, Caption & Retention][bounty-page].

`main.py` produces a single file, `/output/entry.txt`, holding a
tight, reusable recipe for AI Shorts: an opening hook for the first
two seconds (a 06:00 alarm, a balance that shifted overnight, the
spoken line "I slept. My AI didn't.", and the open question — win or
loss?), a caption recipe (word-by-word, bold white, money words in
yellow since they mark the payoff, anchored at the bottom), a
beat-by-beat retention map (buy at 02:00, sell at 03:30, stake at
05:00, the single failure at 24s, fresh hooks at 8s and 24s, the
balance today plus tomorrow's question at 28s), a close that loops
back to the alarm, the rule for carrying all three locks into the
next Short in the series, and the fixed tool chain (CapCut + 11Labs,
9:16, a cut every 1.5s) — each beat mapped onto the example Short "I Let My AI Farm a Testnet While I Slept".

Run `python3 main.py` (set `MAKEFUN_OUTPUT_DIR` first if you want the
file somewhere other than `/output`) and it reports the entry size (279 chars,
within the 1–280 gate) together with its SHA-256. It touches no
network, reads no clock, and uses no randomness, so two runs write
identical bytes.

## Contents

- `main.py` — the entry program; the winning text lives in the
  `WINNING_FORMULA` constant.
- `candidates.md` — fourteen draft formulas, each scored against the
  brief; the winner (R1, a revised B1) took 24/25.
- `LICENSE` — MIT license text.
