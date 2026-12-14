"""Minimum spanning tree total weight, exact for weights below 2**62.

Reads the single graph file in /input and writes the answer to the
matching file in /output. Kruskal's algorithm over an index sort:
endpoints and weights stay in three flat lists parsed in C, only the
edge indices are sorted (by weight lookup), and union-find with path
halving and union by size runs inline in the scan loop so the common
case is a handful of list lookups per edge. The scan stops as soon as
the tree is complete; a graph that never completes answers -1.
"""

import os
import sys


def solve(data):
    # Header first: too few edges to span, or a lone vertex, needs no parse.
    head, _, _ = data.partition(b"\n")
    n, m = map(int, head.split())
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    ints = list(map(int, data.split()))
    us = ints[2::3]
    vs = ints[3::3]
    ws = ints[4::3]
    del ints

    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        ru = parent[u]
        rv = parent[v]
        if ru == rv and ru != u:
            # Both endpoints already hang off the same parent, so they
            # are in one component; no find needed. This is the common
            # case once the tree is nearly complete (dense graphs, and
            # the tail of disconnected ones).
            continue
        if ru != u:
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            parent[u] = ru
        if rv != v:
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            need -= 1
            if not need:
                return total
    return -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if not names:
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")
        return
    name = names[0]
    with open("/input/" + name, "rb") as f:
        answer = solve(f.read())
    stem = name.rsplit(".", 1)[0] if "." in name else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
