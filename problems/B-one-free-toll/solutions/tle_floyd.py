#!/usr/bin/env python3
"""Wrong: Floyd-Warshall with a coupon scan. TLE for n around 80+."""

import sys

INF = 10**18


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    dist = [[INF] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dist[i][i] = 0
    edges: list[tuple[int, int, int]] = []
    idx = 2
    for _ in range(m):
        u, v, w = data[idx], data[idx + 1], data[idx + 2]
        idx += 3
        dist[u][v] = min(dist[u][v], w)
        edges.append((u, v, w))
    for k in range(1, n + 1):
        dk = dist[k]
        for i in range(1, n + 1):
            dik = dist[i][k]
            if dik >= INF:
                continue
            di = dist[i]
            for j in range(1, n + 1):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    ans = dist[1][n]
    for u, v, _w in edges:
        if dist[1][u] < INF and dist[v][n] < INF:
            ans = min(ans, dist[1][u] + dist[v][n])
    print(-1 if ans >= INF else ans)


if __name__ == "__main__":
    main()
