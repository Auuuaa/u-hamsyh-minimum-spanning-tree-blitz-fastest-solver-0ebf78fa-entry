# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?referral=j8zsssgk)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Auuuaa/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?referral=j8zsssgk)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Auuuaa/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?referral=j8zsssgk)

Entry for the [Minimum Spanning Tree Blitz](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?referral=j8zsssgk) bounty on make.fun.

## Solver

`main.py` (Python 3.13, standard library only) reads the graph from
`/input/<id>.in` and writes the exact MST total weight — or `-1` when the
graph is disconnected — to `/output/<id>.out`.

Algorithm: **Kruskal** — sort all edges by weight, then greedily take edges
that join different components with an iterative union-find (path halving +
union by size). All weights are exact Python integers (up to 2^62 − 1, totals
past 2^63), so no floating point anywhere. Loops and repeated edges are
handled naturally; a single vertex answers `0`.

Speed: bulk input parsing via `map(int, data.split())`, edges stored as
`(weight, u, v)` tuples for a plain `list.sort()`, and an early exit as soon
as `n − 1` tree edges are taken.
