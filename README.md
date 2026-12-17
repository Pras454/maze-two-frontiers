# maze-two-frontiers

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Pras454/maze-two-frontiers/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Pras454/maze-two-frontiers/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

**Two Frontiers, No Bounds Checks** — shortest S-to-E path lengths for
grid mazes in pure Python 3.13, as fast as possible.

How it stays fast:

- Bidirectional breadth-first search, one whole level at a time, always
  expanding the smaller frontier, so open grids explore about half the
  area and a shut-in exit ends a no-path maze almost at once.
- The grid keeps its newline bytes (stride = width + 1) with a pad row of
  walls above and below, so steps off any edge land on a byte that is
  never an open cell and the inner loop needs no bounds checks.
- Visited cells are marked in place in one bytearray ('A' from S, 'B'
  from E); no distance array, no queue objects, no per-cell tuples.
- The meeting length dist_s + dist_e + 1 is computed once per level,
  not once per neighbour check.

Reads the single file in `/input` (mazes separated by a blank line),
writes one answer line per maze to `/output`.

MIT licensed.
