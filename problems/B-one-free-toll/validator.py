"""Validator for One Free Toll."""

from __future__ import annotations

N_MAX = 100_000
M_MAX = 200_000
W_MAX = 1_000_000_000


def validate(text: str) -> None:
    if not text.endswith("\n"):
        raise ValueError("input must end with a newline")
    lines = text.splitlines()
    if not lines:
        raise ValueError("empty input")
    try:
        n, m = map(int, lines[0].split())
    except ValueError as exc:
        raise ValueError("n m must be integers") from exc
    if not (2 <= n <= N_MAX):
        raise ValueError(f"n out of range: {n}")
    if not (1 <= m <= M_MAX):
        raise ValueError(f"m out of range: {m}")
    if len(lines) != m + 1:
        raise ValueError(f"expected {m + 1} lines, got {len(lines)}")
    for i in range(1, m + 1):
        parts = lines[i].split()
        if len(parts) != 3:
            raise ValueError(f"edge {i} must have 3 integers")
        u, v, w = map(int, parts)
        if not (1 <= u <= n and 1 <= v <= n):
            raise ValueError(f"endpoint out of range on edge {i}")
        if u == v:
            raise ValueError(f"self-loop on edge {i}")
        if not (1 <= w <= W_MAX):
            raise ValueError(f"weight out of range on edge {i}")
