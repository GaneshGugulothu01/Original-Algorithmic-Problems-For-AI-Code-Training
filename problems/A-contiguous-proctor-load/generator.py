"""Test generators, including dedicated hacking tests for each known WA."""

from __future__ import annotations

import random


def _fmt(n: int, k: int, a: list[int]) -> str:
    return f"{n} {k}\n{' '.join(map(str, a))}\n"


def gen_random(rng: random.Random, n: int, k: int, amax: int) -> str:
    a = [rng.randint(1, amax) for _ in range(n)]
    return _fmt(n, k, a)


def gen_k_equals_n(rng: random.Random, n: int, amax: int) -> str:
    a = [rng.randint(1, amax) for _ in range(n)]
    return _fmt(n, n, a)


def gen_k_equals_1(rng: random.Random, n: int, amax: int) -> str:
    a = [rng.randint(1, amax) for _ in range(n)]
    return _fmt(n, 1, a)


def gen_one_spike(rng: random.Random, n: int, k: int) -> str:
    a = [1] * n
    a[rng.randrange(n)] = 10**9
    return _fmt(n, k, a)


def gen_all_equal(n: int, k: int, value: int) -> str:
    return _fmt(n, k, [value] * n)


def hack_equal_length() -> str:
    # Equal-length split -> 10; optimal contiguous split -> 9.
    return _fmt(4, 2, [1, 1, 1, 9])


def hack_greedy_average() -> str:
    # Greedy fill-to-average first block of 6, leftover 13, max 13. Optimal 12.
    return _fmt(4, 2, [6, 6, 6, 1])


def hack_binary_search_off_by_one() -> str:
    return _fmt(1, 1, [5])


def hack_int_overflow() -> str:
    return _fmt(3, 1, [10**9, 10**9, 10**9])


def hack_equal_length_three() -> str:
    return _fmt(5, 3, [5, 1, 1, 1, 5])


def handmade_suite() -> dict[str, str]:
    return {
        "sample": _fmt(5, 2, [1, 2, 3, 4, 5]),
        "single": _fmt(1, 1, [42]),
        "k_eq_n": _fmt(4, 4, [9, 8, 7, 6]),
        "k_eq_1": _fmt(4, 1, [1, 2, 3, 4]),
        "hack_equal_length": hack_equal_length(),
        "hack_greedy_average": hack_greedy_average(),
        "hack_binary_search_off_by_one": hack_binary_search_off_by_one(),
        "hack_int_overflow": hack_int_overflow(),
        "hack_equal_length_three": hack_equal_length_three(),
        "all_ones": gen_all_equal(10, 3, 1),
    }


def generated_suite(fast: bool = False) -> dict[str, str]:
    rng = random.Random(20260824)
    tests: dict[str, str] = {}
    sizes = [10, 20, 50] if fast else [10, 30, 80, 200, 500]
    for i, n in enumerate(sizes):
        k = rng.randint(1, n)
        amax = 20 if n >= 200 else 1000
        tests[f"rand_{n}"] = gen_random(rng, n, k, amax)
        tests[f"k1_{n}"] = gen_k_equals_1(rng, n, amax)
        tests[f"kn_{n}"] = gen_k_equals_n(rng, n, amax)
        tests[f"spike_{n}"] = gen_one_spike(rng, n, max(1, n // 3))
    tests["tle_bait"] = gen_random(rng, 500, 200, 40)
    if not fast:
        tests["large_random"] = gen_random(rng, 2000, 17, 10**6)
        tests["large_k1"] = gen_k_equals_1(rng, 2000, 100)
    return tests
