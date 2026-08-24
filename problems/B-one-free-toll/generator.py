"""Generators and named hacks for One Free Toll."""

from __future__ import annotations

import random


def _fmt(n: int, edges: list[tuple[int, int, int]]) -> str:
    lines = [f"{n} {len(edges)}"]
    lines.extend(f"{u} {v} {w}" for u, v, w in edges)
    return "\n".join(lines) + "\n"


def gen_path(n: int, w: int = 1) -> str:
    edges = [(i, i + 1, w) for i in range(1, n)]
    return _fmt(n, edges)


def gen_random_connected(rng: random.Random, n: int, extra: int, wmax: int) -> str:
    edges: list[tuple[int, int, int]] = []
    for i in range(1, n):
        w = rng.randint(1, wmax)
        edges.append((i, i + 1, w))
    for _ in range(extra):
        u = rng.randint(1, n)
        v = rng.randint(1, n)
        if u == v:
            continue
        w = rng.randint(1, wmax)
        edges.append((u, v, w))
    return _fmt(n, edges)


def hack_coupon_on_shortest_path() -> str:
    # Shortest path 1-2-4 cost 20; coupon on that path -> 10.
    # Better: 1-3-4, coupon the 100, cost 1.
    n = 4
    edges = [
        (1, 2, 10),
        (2, 4, 10),
        (1, 3, 100),
        (3, 4, 1),
    ]
    return _fmt(n, edges)


def hack_undirected() -> str:
    # 1 -> 2 -> 3, plus a reverse 3 -> 2 that only an undirected solver uses.
    # True directed answer is 5. Undirected might find 1->2<-3 nonsense... 
    # Stronger: 1->n with weight 100, and n->1 with weight 1 (reverse).
    # Undirected solver sees a cheap 1--n of weight 1.
    return _fmt(3, [(1, 2, 100), (2, 3, 100), (3, 1, 1)])


def hack_int_overflow() -> str:
    return _fmt(4, [(1, 2, 10**9), (2, 3, 10**9), (3, 4, 10**9)])


def hack_weighted_as_bfs() -> str:
    # Hop count is 3; WA prints hops-1 = 2. True cost is 10 (coupon one edge of 5).
    return _fmt(4, [(1, 2, 5), (2, 3, 5), (3, 4, 5)])


def hack_disconnected() -> str:
    return _fmt(4, [(1, 2, 5), (3, 4, 5)])


def handmade_suite() -> dict[str, str]:
    return {
        "sample": _fmt(4, [(1, 2, 5), (2, 4, 5), (1, 3, 100), (3, 4, 1)]),
        "path": gen_path(5, 3),
        "direct": _fmt(2, [(1, 2, 7)]),
        "hack_coupon_on_shortest_path": hack_coupon_on_shortest_path(),
        "hack_undirected": hack_undirected(),
        "hack_int_overflow": hack_int_overflow(),
        "hack_weighted_as_bfs": hack_weighted_as_bfs(),
        "hack_disconnected": hack_disconnected(),
    }


def generated_suite(fast: bool = False) -> dict[str, str]:
    rng = random.Random(4242)
    tests: dict[str, str] = {}
    sizes = [6, 12] if fast else [8, 20, 40, 80]
    for n in sizes:
        tests[f"rand_{n}"] = gen_random_connected(rng, n, n, 50)
        tests[f"path_{n}"] = gen_path(n, rng.randint(1, 9))
    tests["tle_bait"] = gen_random_connected(rng, 320, 80, 20)
    if not fast:
        tests["large"] = gen_random_connected(rng, 400, 400, 1000)
    return tests
