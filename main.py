"""Shortest Path Blitz solver.

Reads the single case in /input/<id>.in and writes answers to
/output/<id>.out. Directed graph, non-negative integer weights up to
10^12, exact integer answers (paths can pass 2^53).

Strategy: group queries by source and run one Dijkstra per distinct
source, stopping as soon as every target asked from that source is
settled. Heap keys pack (distance, node) into one int
(distance << 15 | node; node < 25000 < 2^15) so heap comparisons are
plain int comparisons. The distance array is allocated once and reset
through a touched list, so many-source cases never pay for a fresh
[N] list per source.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    app = [a.append for a in adj]
    i = 3
    end = 3 + 3 * m
    while i < end:
        app[nums[i]]((nums[i + 1], nums[i + 2]))
        i += 3

    ans = [-1] * q
    by_source = {}
    i = end
    for j in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[j] = 0
        else:
            lst = by_source.get(s)
            if lst is None:
                by_source[s] = [(t, j)]
            else:
                lst.append((t, j))

    dist = [INF] * n
    pop, push = heappop, heappush
    for s, targets in by_source.items():
        if not adj[s]:
            continue  # no edge out: every target stays -1
        wanted = set()
        for t, _ in targets:
            wanted.add(t)
        remaining = len(wanted)

        touched = [s]
        tappend = touched.append
        dist[s] = 0
        heap = [s]  # key = (0 << 15) | s
        while heap:
            key = pop(heap)
            d = key >> 15
            u = key & 32767
            if d != dist[u]:
                continue
            if u in wanted:
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        tappend(v)
                    dist[v] = nd
                    push(heap, (nd << 15) | v)

        for t, j in targets:
            dv = dist[t]
            if dv != INF:
                ans[j] = dv
        for v in touched:
            dist[v] = INF

    return ans


def main():
    names = os.listdir("/input")
    name = names[0]
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_name, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
