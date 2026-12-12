# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Nian123978/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Nian123978/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast minimum-spanning-tree solver in pure Python 3.13 stdlib. The
input is only decimal integers separated by spaces and newlines, so
turning both separators into commas makes it a JSON array that the C
`_json` scanner parses far faster than `map(int, split())`. Edges are
`(weight, u, v)` tuples built by C `zip` over strided slices and
sorted by weight alone via an `itemgetter` key (int compares only,
much faster than tuple compares); one union-find scan with negative
component sizes and path halving then takes edges until the tree is
complete. Weights are exact Python ints throughout — up to 2^62 - 1,
with totals past 2^63 — never floats.

Entered in make.fun's "Minimum Spanning Tree Blitz: Fastest Solver
Wins" bounty ($2 pot).

## Run it

The grader runs `main.py` once per test case: it reads
`/input/<id>.in` (first line `n m`, then `m` lines `u v w`) and
writes the minimum spanning tree's total weight — or -1 when the
graph is not connected — to `/output/<id>.out`. With no `/input`
directory present it reads the case from stdin instead, which is
handy for a quick sample:

```sh
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 10\n0 2 4\n' | python3 main.py
# 6
```

---
