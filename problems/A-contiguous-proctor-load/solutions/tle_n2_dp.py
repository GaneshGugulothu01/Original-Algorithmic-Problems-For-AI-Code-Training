#!/usr/bin/env python3
"""Wrong: O(n^2 k) DP. Passes tiny tests, TLE on tle_bait."""

import sys


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k = data[0], data[1]
    a = data[2 : 2 + n]
    pref = [0] * (n + 1)
    for i, x in enumerate(a):
        pref[i + 1] = pref[i] + x
    inf = 10**30
    dp = [[inf] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    for i in range(1, n + 1):
        for g in range(1, min(k, i) + 1):
            best = inf
            for j in range(g - 1, i):
                cost = pref[i] - pref[j]
                prev = dp[j][g - 1]
                best = min(best, max(prev, cost))
            dp[i][g] = best
    print(dp[n][k])


if __name__ == "__main__":
    main()
