# Shortest Path Blitz — Fastest Solver Wins

[![u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/P0hyujs/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)

[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/P0hyujs/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)

Exact shortest-path solver in pure Python stdlib, built for the
[make.fun Shortest Path Blitz bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

Queries are grouped by source (one Dijkstra per distinct source, early-stop
once all its targets settle), with packed-integer heap keys and a reused
distance array reset via a touched list. Verified against Bellman-Ford on
300 random graphs, including zero weights, parallel edges, self-loops, and
distances beyond 2^53.

## Run

```
python3 main.py
# reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
