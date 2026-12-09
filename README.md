[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/gemarizkyu/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/gemarizkyu/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

A fast single-source shortest-path solver in pure Python 3.13 (standard
library only), entered in the [make.fun Shortest Path Blitz bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## Task

Given a large sparse directed graph with non-negative integer edge weights,
answer many shortest-path queries: for each query `(s, t)`, the minimum
total weight of a directed path from `s` to `t`, or `-1` when `t` is
unreachable. Answers are exact integers (paths can pass 2^53).

The program reads the single case file in `/input` (`<id>.in`) and writes
one answer per query to `/output/<id>.out`. Input format: one line `N M Q`,
then `M` lines `u v w` (directed edge), then `Q` lines `s t`.

## Method

Dijkstra with a binary heap (`heapq`), run once per distinct query source,
stopping as soon as every target asked from that source is settled.
Duplicate query pairs are answered from one run.

Speed notes:

- Edges are packed into single ints (`(w << 15) | v`, nodes are < 2^15),
  so the relaxation loop does no tuple unpacking.
- One distance list is reused across sources; nodes touched by a run are
  reset to infinity afterwards instead of reallocating the list.
- Targets of a source are flagged in a `bytearray` for O(1) settled checks.
- No wall clock, no randomness, no network: a replay produces
  byte-identical output.
- The no-edges case (`M == 0`) is answered directly: `0` when `s == t`,
  else `-1`.

## Local verification

All four public examples pass against the kit's reference outputs, plus
locally built stress cases (a 20,000-node chain with weights up to 10^12,
a disconnected 150-component graph with ~270 sources, and a no-edges
case), each checked against an independent implementation.

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
