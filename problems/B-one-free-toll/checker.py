"""Independent shortest-path-with-one-coupon checker."""

from __future__ import annotations

import heapq

INF = 10**30


def parse_input(text: str) -> tuple[int, int, list[tuple[int, int, int]]]:
    lines = [ln for ln in text.strip().splitlines() if ln.strip() != ""]
    n, m = map(int, lines[0].split())
    edges: list[tuple[int, int, int]] = []
    if len(lines) != m + 1:
        raise ValueError("edge count does not match m")
    for i in range(1, m + 1):
        u, v, w = map(int, lines[i].split())
        edges.append((u, v, w))
    return n, m, edges


def dijkstra(n: int, adj: list[list[tuple[int, int]]], src: int) -> list[int]:
    dist = [INF] * (n + 1)
    dist[src] = 0
    pq: list[tuple[int, int]] = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def official_answer(n: int, edges: list[tuple[int, int, int]]) -> int:
    g: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
    rg: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        g[u].append((v, w))
        rg[v].append((u, w))
    d1 = dijkstra(n, g, 1)
    dn = dijkstra(n, rg, n)
    ans = d1[n]
    for u, v, _w in edges:
        if d1[u] < INF and dn[v] < INF:
            ans = min(ans, d1[u] + dn[v])
    return -1 if ans >= INF else ans


def parse_output(text: str) -> int:
    tokens = text.strip().split()
    if len(tokens) != 1:
        raise ValueError("output must be a single integer")
    return int(tokens[0])


def check(inp: str, out: str) -> tuple[str, str]:
    try:
        n, _m, edges = parse_input(inp)
    except (ValueError, IndexError) as exc:
        return "FAIL", f"bad input: {exc}"
    try:
        got = parse_output(out)
    except ValueError as exc:
        return "PE", str(exc)
    expect = official_answer(n, edges)
    if got != expect:
        return "WA", f"expected {expect}, got {got}"
    return "OK", "matches independent two-dijkstra + coupon scan"
