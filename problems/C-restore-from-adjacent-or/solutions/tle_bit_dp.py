#!/usr/bin/env python3
"""Wrong: unpruned exponential search. Tiny tests may finish; tle_bait must not."""

import sys

sys.setrecursionlimit(10000)


def ok(a: list[int], b: list[int]) -> bool:
    return all((a[i] | a[i + 1]) == b[i] for i in range(len(b)))


def rec(i: int, n: int, b: list[int], a: list[int], alphabet: int) -> bool:
    if i == n:
        return ok(a, b)
    for val in range(alphabet):
        a[i] = val
        if rec(i + 1, n, b, a, alphabet):
            return True
    return False


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    b = data[1:]
    a = [0] * n
    alphabet = 3 if n <= 4 else 8
    if rec(0, n, b, a, alphabet):
        print(" ".join(map(str, a)))
    else:
        print(-1)


if __name__ == "__main__":
    main()
