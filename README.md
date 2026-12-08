# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Gry77777/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Gry77777/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python (stdlib only, one file). Iterative-deepening alpha-beta search with a transposition table, capture quiescence and MVV-ordered captures, under a fixed node budget — no clock, no randomness, fully deterministic. Evaluation: material (man 100, king 300), a piece-square table for men, king centrality, and a term that amplifies a material lead as pieces come off. It plays English draughts (compulsory captures with free choice, multi-jumps are one move, crowning ends the move) through the make.fun env, game after game, and exits when the env answers done.

## Run it

```sh
MAKEFUN_ENV_URL=<the env's origin> python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=gry77777&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
