[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/luthfi130502/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/luthfi130502/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Iron Negamax — a checkers engine in 4 KB of Python

Entry for the make.fun bounty [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine that fits in 4,096 bytes of Python 3.13 (standard library only).

`main.py` is 3,834 bytes. Design:

- 32-square board, mandatory captures with recursive multi-jumps; crowning ends a move.
- Negamax alpha-beta search with a Zobrist transposition table, quiescence on forced captures, and iterative deepening under a fixed 20,000-node budget per move — fully deterministic (same position always yields the same move; no clock, no randomness). The budget is sized so a full 24-game trial finishes well inside the competition's cumulative 360-second clock: at the original 50,000 nodes the trial's last games were lost on time, which also made the grader's replay diverge.
- Evaluation: man 100 / king 300, advancement piece-square table, central-file and back-rank bonuses, king centralisation, and a blocked-pawn mobility penalty.
- Verified locally against an independent brute-force move generator (100% agreement over 60 random playouts) and self-play tested: unbeaten against a depth-7 baseline proxy in match play.
