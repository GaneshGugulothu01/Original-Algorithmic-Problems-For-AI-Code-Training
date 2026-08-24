"""Validator for Restore From Adjacent OR."""

from __future__ import annotations

N_MAX = 200_000
B_MAX = (1 << 30) - 1


def validate(text: str) -> None:
    if not text.endswith("\n"):
        raise ValueError("input must end with a newline")
    lines = text.splitlines()
    if len(lines) != 2:
        raise ValueError(f"expected 2 lines, got {len(lines)}")
    try:
        n = int(lines[0].split()[0])
    except ValueError as exc:
        raise ValueError("n must be an integer") from exc
    if len(lines[0].split()) != 1:
        raise ValueError("first line must contain only n")
    if not (2 <= n <= N_MAX):
        raise ValueError(f"n out of range: {n}")
    try:
        b = list(map(int, lines[1].split()))
    except ValueError as exc:
        raise ValueError("b must be integers") from exc
    if len(b) != n - 1:
        raise ValueError(f"expected {n - 1} values, got {len(b)}")
    if any(not (0 <= x <= B_MAX) for x in b):
        raise ValueError("b_i out of range")
