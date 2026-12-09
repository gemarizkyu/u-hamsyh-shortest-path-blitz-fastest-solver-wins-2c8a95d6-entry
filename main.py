"""Shortest Path Blitz: fast single-source shortest-path solver.

Reads the single case file in the input mount (<id>.in) and writes one
answer per query to the output mount (<id>.out). The mounts are resolved
from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when the driver sets them,
falling back to /input and /output (the paths the sandboxed grader
mounts). Pure Python 3.13 standard library, no network,
no wall clock, no randomness: a replay produces byte-identical output.

Method: Dijkstra with a binary heap, run once per distinct query source,
stopping as soon as every target asked from that source is settled.
Edges are packed into single ints ((w << 15) | v, nodes are < 2**15) so
the inner loop does no tuple unpacking, and one distance list is reused
across sources (touched nodes are reset to infinity afterwards).
"""

import os
from heapq import heappush, heappop

INF = 1 << 62
SHIFT = 15
MASK = (1 << SHIFT) - 1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(input_dir))
    name = names[0]
    case_id = name[:-3] if name.endswith(".in") else name
    with open(input_dir + "/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    if m == 0:
        # No edges at all: a query is answered 0 when s == t, else -1.
        idx = 3
        lines = []
        for _ in range(q):
            lines.append("0" if nums[idx] == nums[idx + 1] else "-1")
            idx += 2
        os.makedirs(output_dir, exist_ok=True)
        with open(output_dir + "/" + case_id + ".out", "w") as f:
            f.write("\n".join(lines) + "\n")
        return

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((w << SHIFT) | v)

    ans = [-1] * q
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        per_src = by_src.get(s)
        if per_src is None:
            by_src[s] = {t: [qi]}
        else:
            lst = per_src.get(t)
            if lst is None:
                per_src[t] = [qi]
            else:
                lst.append(qi)

    dist = [INF] * n
    touched = []
    push = heappush
    pop = heappop
    for s, targets in by_src.items():
        is_target = bytearray(n)
        for t in targets:
            is_target[t] = 1
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if is_target[u]:
                for qi in targets[u]:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            au = adj[u]
            for e in au:
                nd = d + (e >> SHIFT)
                v = e & MASK
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in touched:
            dist[v] = INF
        touched.clear()

    out = "\n".join(map(str, ans)) + "\n"
    os.makedirs(output_dir, exist_ok=True)
    with open(output_dir + "/" + case_id + ".out", "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
