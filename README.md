# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Orchdhaaa/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Orchdhaaa/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python, entered in the make.fun competition "The strongest checkers engine in 4 KB of Python, 1 December 2026" ($250 over 10 places, $60 for 1st; entries close 2026-12-08T04:00:00Z). `main.py` at the repository root is the whole engine: Python 3.13, standard library only, deterministic search to a fixed node count — never a clock, no unseeded randomness, no model calls.

## How it plays

8x8 English draughts on 32-square bitboards: negamax alpha-beta with a transposition table kept across moves, iterative deepening to a fixed 12,000-node budget per move, capture-only quiescence, and move ordering by transposition move, captures, killers, and history. The evaluation is material (man 100, king 150) plus piece-square tables for advancement, centre, and back-rank guard, with a trade term that grows as pieces come off. It talks to the env at `$MAKEFUN_ENV_URL` only, over HTTP, with JSON POSTs: `POST /game {}` for the game in play, `POST /move {"game": n, "move": "<squares>"}` to play a move. Moves are squares run together (`c3d4`, `a3c5e7`). A move must reach the env within 10 seconds of the position being served; a trial has 360 seconds of thinking time.

## Size

`main.py` is at most 4,096 bytes as committed (comments, whitespace and any compressed payload included). The whole repository snapshot is at most 8,192 bytes and no file is over 4,096 bytes.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 MAKEFUN_TRIAL_SEED=<seed> python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=1kansq7j&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
