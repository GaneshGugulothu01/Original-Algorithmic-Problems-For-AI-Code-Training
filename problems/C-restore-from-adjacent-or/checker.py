"""Checker for Restore From Adjacent OR — multiple valid arrays."""

from __future__ import annotations

BIT_LIMIT = 1 << 30


def parse_input(text: str) -> tuple[int, list[int]]:
    lines = text.strip().splitlines()
    n = int(lines[0].split()[0])
    b = list(map(int, lines[1].split()))
    if len(b) != n - 1:
        raise ValueError("b must have n-1 integers")
    return n, b


def construct(n: int, b: list[int]) -> list[int] | None:
    a = [0] * n
    a[0] = b[0]
    a[n - 1] = b[n - 2]
    for i in range(1, n - 1):
        a[i] = b[i - 1] & b[i]
    for i in range(n - 1):
        if (a[i] | a[i + 1]) != b[i]:
            return None
    return a


def possible(n: int, b: list[int]) -> bool:
    return construct(n, b) is not None


def parse_output(text: str, n: int) -> list[int] | None:
    """Return None for -1, else the array."""
    tokens = text.strip().split()
    if len(tokens) == 1 and tokens[0] == "-1":
        return None
    if len(tokens) != n:
        raise ValueError(f"expected -1 or {n} integers")
    vals = [int(t) for t in tokens]
    return vals


def check(inp: str, out: str) -> tuple[str, str]:
    try:
        n, b = parse_input(inp)
    except (ValueError, IndexError) as exc:
        return "FAIL", f"bad input: {exc}"
    ok_exists = possible(n, b)
    try:
        got = parse_output(out, n)
    except ValueError as exc:
        return "PE", str(exc)
    if not ok_exists:
        if got is None:
            return "OK", "correctly reports impossible"
        return "WA", "instance is impossible, expected -1"
    if got is None:
        return "WA", "instance is possible, but got -1"
    for x in got:
        if x < 0 or x >= BIT_LIMIT:
            return "WA", f"value {x} outside [0, 2^30)"
    for i in range(n - 1):
        if (got[i] | got[i + 1]) != b[i]:
            return "WA", f"a[{i}] | a[{i+1}] = {got[i] | got[i+1]}, expected {b[i]}"
    return "OK", "valid restoration (not necessarily unique)"
