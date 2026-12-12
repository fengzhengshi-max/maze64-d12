"""64-Maze Blitz solver: shortest S->E path for a batch of grid mazes.

Reads the batch from the single file in the input directory
($MAKEFUN_INPUT_DIR, default /input) and writes one answer per maze to
the matching .out file in the output directory ($MAKEFUN_OUTPUT_DIR,
default /output). With no input file it falls back to stdin/stdout so
the brief's sample check works too.

Method: bidirectional breadth-first search on a flat, wall-padded
bytearray. Each side expands one whole layer at a time, always the
smaller frontier, so an 'E' shut in a small pocket is proved
unreachable after exploring only the pocket, and open grids are
searched from both ends at once. The first time a layer touches a cell
the other side has visited, the answer is da + db + 1: before that
expansion the visited sets were disjoint, which forces the true
distance above da + db, and the touching edge gives a path of exactly
da + db + 1. Cell codes after translation: 0 open, 1 wall (the padding
ring included, so neighbour offsets need no bounds checks), 2 visited
from S, 3 visited from E.
"""

import os
import sys

# '.' and the S/E cells become 0 (open); '#' and the \x01 padding
# become 1 (wall).
_TABLE = bytes(0 if c in b".SE" else 1 for c in range(256))
_WALL_ROWS = {}


def solve_maze(rows, r_count, c_count):
    width = c_count + 2
    wall_row = _WALL_ROWS.get(width)
    if wall_row is None:
        wall_row = _WALL_ROWS[width] = b"\x01" * width
    parts = [wall_row]
    append = parts.append
    for row in rows:
        append(b"\x01" + row + b"\x01")
    append(wall_row)
    raw = b"".join(parts)
    start = raw.find(83)  # 'S', already at its padded-grid offset
    goal = raw.find(69)   # 'E'
    grid = bytearray(raw.translate(_TABLE))
    grid[start] = 2
    grid[goal] = 3

    front_a = [start]
    front_b = [goal]
    dist_a = dist_b = 0
    g = grid
    w = width
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            add = nxt.append
            for p in front_a:
                n = p - 1
                v = g[n]
                if not v:
                    g[n] = 2
                    add(n)
                elif v == 3:
                    return dist_a + dist_b + 1
                n = p + 1
                v = g[n]
                if not v:
                    g[n] = 2
                    add(n)
                elif v == 3:
                    return dist_a + dist_b + 1
                n = p - w
                v = g[n]
                if not v:
                    g[n] = 2
                    add(n)
                elif v == 3:
                    return dist_a + dist_b + 1
                n = p + w
                v = g[n]
                if not v:
                    g[n] = 2
                    add(n)
                elif v == 3:
                    return dist_a + dist_b + 1
            front_a = nxt
            dist_a += 1
        else:
            nxt = []
            add = nxt.append
            for p in front_b:
                n = p - 1
                v = g[n]
                if not v:
                    g[n] = 3
                    add(n)
                elif v == 2:
                    return dist_a + dist_b + 1
                n = p + 1
                v = g[n]
                if not v:
                    g[n] = 3
                    add(n)
                elif v == 2:
                    return dist_a + dist_b + 1
                n = p - w
                v = g[n]
                if not v:
                    g[n] = 3
                    add(n)
                elif v == 2:
                    return dist_a + dist_b + 1
                n = p + w
                v = g[n]
                if not v:
                    g[n] = 3
                    add(n)
                elif v == 2:
                    return dist_a + dist_b + 1
            front_b = nxt
            dist_b += 1
    return -1


def solve(data):
    tokens = data.split()
    if not tokens:
        return b""
    total = int(tokens[0])
    answers = []
    i = 1
    for _ in range(total):
        r_count = int(tokens[i])
        c_count = int(tokens[i + 1])
        i += 2
        rows = tokens[i:i + r_count]
        i += r_count
        answers.append(str(solve_maze(rows, r_count, c_count)))
    return ("\n".join(answers) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        names = sorted(os.listdir(in_dir))
    except OSError:
        names = []
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None and names:
        in_name = names[0]
    if in_name is None:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))
        return
    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    out_path = os.path.join(out_dir, out_name)
    try:
        fh = open(out_path, "wb")
    except OSError:
        os.makedirs(out_dir, exist_ok=True)
        fh = open(out_path, "wb")
    with fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
