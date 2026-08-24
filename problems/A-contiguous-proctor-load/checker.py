"""Independent checker for Contiguous Proctor Load.

The answer is unique. We still recompute it (binary search) instead of
diffing against a golden file, so a wrong official output cannot hide.
"""

from __future__ import annotations


def parse_input(text: str) -> tuple[int, int, list[int]]:
    lines = text.strip().splitlines()
    if len(lines) < 2:
        raise ValueError("input must have two lines")
    n_s, k_s = lines[0].split()
    n, k = int(n_s), int(k_s)
    a = list(map(int, lines[1].split()))
    if n != len(a):
        raise ValueError("n does not match array length")
    return n, k, a


def feasible(a: list[int], k: int, cap: int) -> bool:
    used = 1
    cur = 0
    for x in a:
        if x > cap:
            return False
        if cur + x <= cap:
            cur += x
        else:
            used += 1
            cur = x
            if used > k:
                return False
    return True


def official_answer(a: list[int], k: int) -> int:
    lo = max(a)
    hi = sum(a)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if feasible(a, k, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def parse_output(text: str) -> int:
    tokens = text.strip().split()
    if len(tokens) != 1:
        raise ValueError("output must be a single integer")
    return int(tokens[0])


def check(inp: str, out: str) -> tuple[str, str]:
    try:
        _n, k, a = parse_input(inp)
    except (ValueError, IndexError) as exc:
        return "FAIL", f"bad input: {exc}"
    try:
        got = parse_output(out)
    except ValueError as exc:
        return "PE", str(exc)
    expect = official_answer(a, k)
    if got != expect:
        return "WA", f"expected {expect}, got {got}"
    return "OK", "matches independent binary search"
