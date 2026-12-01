# tiny-checkers

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Aldrinxjarot/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Aldrinxjarot/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201

A checkers (English draughts) engine in a single `main.py` under 4,096 bytes:
bitboard move generation on the 32 dark squares, negamax alpha-beta search
with a transposition table, capture extensions at the horizon, iterative
deepening under a fixed node budget (never a clock, so replays match), and a
compact evaluation — material, advancement, back-rank guard, centre control
and an endgame material-scaling term. It plays the make.fun house ladder
through the contest env, one move at a time, deriving every move only from
the position served.
