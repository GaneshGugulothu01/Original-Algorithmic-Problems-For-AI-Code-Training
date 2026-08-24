"""Strict format/bounds checks for Contiguous Proctor Load."""

from __future__ import annotations

N_MAX = 200_000
A_MAX = 1_000_000_000


def validate(text: str) -> None:
    if not text.endswith("\n"):
        raise ValueError("input must end with a newline")
    lines = text.splitlines()
    if len(lines) != 2:
        raise ValueError(f"expected 2 lines, got {len(lines)}")
    if lines[0] != " ".join(lines[0].split()) or "\t" in text:
        raise ValueError("first line must be two integers separated by single spaces")
    parts = lines[0].split(" ")
    if len(parts) != 2:
        raise ValueError("first line must contain n and k")
    try:
        n, k = int(parts[0]), int(parts[1])
    except ValueError as exc:
        raise ValueError("n k must be integers") from exc
    if not (1 <= k <= n <= N_MAX):
        raise ValueError(f"require 1 <= k <= n <= {N_MAX}, got n={n} k={k}")
    try:
        a = list(map(int, lines[1].split()))
    except ValueError as exc:
        raise ValueError("array must be integers") from exc
    if len(a) != n:
        raise ValueError(f"expected {n} integers, got {len(a)}")
    if any(not (1 <= x <= A_MAX) for x in a):
        raise ValueError(f"each a_i must be in [1, {A_MAX}]")
