"""Generators for Restore From Adjacent OR."""

from __future__ import annotations

import random


def _fmt(a: list[int]) -> str:
    n = len(a)
    b = [a[i] | a[i + 1] for i in range(n - 1)]
    return f"{n}\n{' '.join(map(str, b))}\n"


def _fmt_b(b: list[int]) -> str:
    n = len(b) + 1
    return f"{n}\n{' '.join(map(str, b))}\n"


def gen_from_random_a(rng: random.Random, n: int, bits: int) -> str:
    mask = (1 << bits) - 1
    a = [rng.randint(0, mask) for _ in range(n)]
    return _fmt(a)


def gen_impossible(rng: random.Random) -> str:
    # 1 | x cannot be 2 if we also need x | y = 1 with conflicting bits.
    return _fmt_b([1, 2, 1])


def hack_no_verify() -> str:
    return _fmt_b([1, 2, 1])


def hack_or_construction() -> str:
    # OR-construction a[i]=b[i-1]|b[i] fails even when AND works.
    return _fmt([1, 0, 2])


def hack_all_zero() -> str:
    return _fmt_b([1, 1])


def hack_always_minus_one() -> str:
    return _fmt([3, 1, 1])


def handmade_suite() -> dict[str, str]:
    return {
        "sample_possible": _fmt([1, 0, 2]),
        "sample_impossible": _fmt_b([1, 2, 1]),
        "zeros": _fmt([0, 0, 0, 0]),
        "same": _fmt([7, 7, 7]),
        "hack_no_verify": hack_no_verify(),
        "hack_or_construction": hack_or_construction(),
        "hack_all_zero": hack_all_zero(),
        "hack_always_minus_one": hack_always_minus_one(),
        "two": _fmt([5, 2]),
    }


def generated_suite(fast: bool = False) -> dict[str, str]:
    rng = random.Random(99)
    tests: dict[str, str] = {}
    sizes = [3, 8] if fast else [3, 6, 12, 40, 100]
    for n in sizes:
        tests[f"rand_{n}"] = gen_from_random_a(rng, n, 6)
        tests[f"rand_bits10_{n}"] = gen_from_random_a(rng, n, 10)
    tests["impossible"] = gen_impossible(rng)
    tests["tle_bait"] = gen_from_random_a(rng, 80, 5)
    if not fast:
        tests["large"] = gen_from_random_a(rng, 2000, 8)
    return tests
