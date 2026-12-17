import os


def solve_maze(maze):
    """Shortest S->E path length in one maze (bytes, rows joined by LF), or -1.

    Bidirectional breadth-first search, one whole level at a time, always
    expanding the smaller frontier. The grid keeps its newline bytes: with
    stride = width + 1 a step left/right off a row lands on a newline (never
    an open cell), and a pad row of walls above and below stops steps off
    the top and bottom, so the inner loop needs no bounds checks at all.

    Cells reached from S are marked 'A', cells reached from E are marked
    'B'; S and E keep their own bytes. Because both sides only ever mark
    whole distance levels, the first step from one side's frontier onto a
    cell the other side marked closes a shortest path of length
    dist_s + dist_e + 1, and a step onto E (or S) itself closes one of
    length dist + 1. If either frontier empties, no path exists.
    """
    nl = maze.find(10)
    width = len(maze) if nl < 0 else nl
    stride = width + 1
    grid = bytearray(b"#" * stride)
    grid += maze
    grid += b"#" * stride
    g = grid
    w = stride
    front_s = [g.find(83)]  # S
    front_e = [g.find(69)]  # E
    dist_s = 0
    dist_e = 0
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            nxt = []
            ap = nxt.append
            for u in front_s:
                v = u - 1
                c = g[v]
                if c == 46:  # .
                    g[v] = 65  # A
                    ap(v)
                elif c == 66:  # B
                    return dist_s + dist_e + 1
                elif c == 69:  # E
                    return dist_s + 1
                v = u + 1
                c = g[v]
                if c == 46:
                    g[v] = 65
                    ap(v)
                elif c == 66:
                    return dist_s + dist_e + 1
                elif c == 69:
                    return dist_s + 1
                v = u - w
                c = g[v]
                if c == 46:
                    g[v] = 65
                    ap(v)
                elif c == 66:
                    return dist_s + dist_e + 1
                elif c == 69:
                    return dist_s + 1
                v = u + w
                c = g[v]
                if c == 46:
                    g[v] = 65
                    ap(v)
                elif c == 66:
                    return dist_s + dist_e + 1
                elif c == 69:
                    return dist_s + 1
            front_s = nxt
            dist_s += 1
        else:
            nxt = []
            ap = nxt.append
            for u in front_e:
                v = u - 1
                c = g[v]
                if c == 46:  # .
                    g[v] = 66  # B
                    ap(v)
                elif c == 65:  # A
                    return dist_s + dist_e + 1
                elif c == 83:  # S
                    return dist_e + 1
                v = u + 1
                c = g[v]
                if c == 46:
                    g[v] = 66
                    ap(v)
                elif c == 65:
                    return dist_s + dist_e + 1
                elif c == 83:
                    return dist_e + 1
                v = u - w
                c = g[v]
                if c == 46:
                    g[v] = 66
                    ap(v)
                elif c == 65:
                    return dist_s + dist_e + 1
                elif c == 83:
                    return dist_e + 1
                v = u + w
                c = g[v]
                if c == 46:
                    g[v] = 66
                    ap(v)
                elif c == 65:
                    return dist_s + dist_e + 1
                elif c == 83:
                    return dist_e + 1
            front_e = nxt
            dist_e += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = "\n".join(
        str(solve_maze(m)) for m in data.rstrip(b"\n").split(b"\n\n")
    )
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(answers + "\n")


main()
