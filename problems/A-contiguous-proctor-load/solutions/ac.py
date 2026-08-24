#!/usr/bin/env python3
"""Intended O(n log sum) solution."""

import sys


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


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k = data[0], data[1]
    a = data[2 : 2 + n]
    lo = max(a)
    hi = sum(a)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if feasible(a, k, mid):
            hi = mid
        else:
            lo = mid + 1
    print(lo)


if __name__ == "__main__":
    main()
