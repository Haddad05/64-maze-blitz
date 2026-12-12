# 64-Maze Blitz: fastest exact BFS solver (v2).
#
# Reads the single batch file from /input/<id>.in and writes the answers
# to /output/<id>.out. Standard input is closed and standard output is not
# read in grading, so this program never touches either of them.
#
# Speed notes (measured locally, wall time incl. Python start):
#   * flat grid padded with walls -> no bounds checks in the hot loop
#   * visited cells are marked by writing '#' into the grid itself, so
#     each neighbour costs exactly one bytearray lookup, no second
#     distance/visited array and no per-cell distance lookup
#   * layer-by-layer BFS: the distance is the layer counter, and 'E' is
#     recognised once per popped cell instead of once per neighbour
#   * unrolled four-neighbour checks, whole-file byte parsing
import os


def solve(g, w, s, e):
    """Shortest 4-way path length from s to e on a wall-padded flat grid.

    g is a bytearray where '#' (35) marks walls; s/e are flat indices.
    Returns -1 when e is unreachable.
    """
    g[s] = 35
    cur = [s]
    nxt = []
    d = 0
    while cur:
        ap = nxt.append
        for i in cur:
            if i == e:
                return d
            j = i - 1
            if g[j] != 35:
                g[j] = 35
                ap(j)
            j = i + 1
            if g[j] != 35:
                g[j] = 35
                ap(j)
            j = i - w
            if g[j] != 35:
                g[j] = 35
                ap(j)
            j = i + w
            if g[j] != 35:
                g[j] = 35
                ap(j)
        cur, nxt = nxt, cur
        del nxt[:]
        d += 1
    return -1


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = lines[idx].split()
        rows = int(r)
        cols = int(c)
        idx += 1
        w = cols + 2
        g = bytearray(b'#' * ((rows + 2) * w))
        s = e = -1
        for row in range(rows):
            line = lines[idx]
            idx += 1
            off = (row + 1) * w + 1
            g[off:off + cols] = line
            si = line.find(b'S')
            if si >= 0:
                s = off + si
            ei = line.find(b'E')
            if ei >= 0:
                e = off + ei
        out.append(str(solve(g, w, s, e)).encode())
    with open('/output/' + name[:-3] + '.out', 'wb') as f:
        f.write(b'\n'.join(out) + b'\n')


if __name__ == '__main__':
    main()
