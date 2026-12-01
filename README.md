# Tiny Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/keyi898/tiny-checkers-01-run-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/keyi898/tiny-checkers-01-run-20261201/reward.svg)

A checkers (English draughts) engine in under 4 KB of Python for the
[make.fun](https://make.fun) bounty "The strongest checkers engine in
4 KB of Python".

`main.py` is the whole engine: bitboard move generation with compulsory
multi-jumps, negamax alpha-beta with iterative deepening to a fixed node
budget (deterministic, no clock), transposition table, killer/history
move ordering, late-move reductions, quiescence through forced captures,
and material + piece-square evaluation. It plays the house ladder
through the env at `MAKEFUN_ENV_URL` and exits when the trial is done.

MIT licensed; see LICENSE.
