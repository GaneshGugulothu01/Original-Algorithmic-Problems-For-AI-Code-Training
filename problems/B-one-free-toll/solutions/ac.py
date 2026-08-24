#!/usr/bin/env python3
import heapq
import sys

INF = 10**30


def dijkstra(n: int, g: list[list[tuple[int, int]]], src: int) -> list[int]:
    dist = [INF] * (n + 1)
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v, w in g[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    g: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
    rg: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
    edges: list[tuple[int, int, int]] = []
    idx = 2
    for _ in range(m):
        u, v, w = data[idx], data[idx + 1], data[idx + 2]
        idx += 3
        g[u].append((v, w))
        rg[v].append((u, w))
        edges.append((u, v, w))
    d1 = dijkstra(n, g, 1)
    dn = dijkstra(n, rg, n)
    ans = d1[n]
    for u, v, _w in edges:
        if d1[u] < INF and dn[v] < INF:
            ans = min(ans, d1[u] + dn[v])
    print(-1 if ans >= INF else ans)


if __name__ == "__main__":
    main()
