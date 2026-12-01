[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![owner](https://img.shields.io/badge/owner-binasalama12-green)](https://github.com/binasalama12)
[![repo](https://img.shields.io/badge/repo-tiny--checkers--01--run--20261201--w7-orange)](https://github.com/binasalama12/tiny-checkers-01-run-20261201-w7)

# Mailbox Quiescence Mobility — Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/binasalama12/tiny-checkers-01-run-20261201-w7/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/binasalama12/tiny-checkers-01-run-20261201-w7/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine in pure Python: mailbox 32-square board, negamax
alpha-beta with transposition table, killer moves, capture-only quiescence
(no stand-pat when a capture is available), and an eval of material (100/130)
+ piece-square + endgame scaling + mobility (legal-move difference x2).
Fixed 10,000-node budget, depth cap 12, fully deterministic — no clock, no
randomness.
