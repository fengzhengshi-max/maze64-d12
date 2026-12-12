# maze64-d12

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fengzhengshi-max/maze64-d12/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fengzhengshi-max/maze64-d12/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest-path solver for a batch of up to 64 grid mazes: for each maze, the fewest 4-direction steps from `S` to `E`, or `-1` when `E` is unreachable. Pure Python 3 standard library, one file (`main.py`).

How it stays fast:

- **Bidirectional BFS, smaller frontier first.** Each side expands one whole layer at a time, always the side whose frontier is smaller. An exit shut inside a small walled pocket is proved unreachable after exploring only the pocket, and open grids are searched from both ends at once instead of flooding the whole diamond from `S`. The first layer that touches a cell the other side has visited gives the exact answer `da + db + 1` (disjoint visited sets before the expansion force the true distance above `da + db`, and the touching edge achieves `da + db + 1`), so no per-cell distance array is needed.
- **Flat wall-padded `bytearray` grid.** Rows are joined with a one-cell wall ring and translated in C to cell codes (0 open, 1 wall, 2/3 visited from each end), so neighbour offsets `p-1`, `p+1`, `p-width`, `p+width` need no bounds checks and no coordinate pairs, dicts or sets are touched per cell.
- **C-speed parsing.** The whole input is split into tokens at once; `S`/`E` are located with `bytes.find` on the already-padded grid.

Local checks: the brief's sample gives `8` / `-1`; 3,000 random mazes (open to 70% walls) match a plain reference BFS exactly; a synthetic worst case of 64 open 120×120 mazes (921,600 cells, above the 250,000-cell hidden-test cap) solves in about 0.11 s locally, and 250,000-cell batches of dense, perfect-maze and unreachable-pocket mazes take roughly 4–27 ms.

## Run it

```sh
# Grader layout: reads the only file in /input, writes /output/<id>.out
# (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the directories).
python3 main.py

# Sample check through stdin/stdout:
printf '2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n' | python3 main.py
# 8
# -1
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=cgq1ed20&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
