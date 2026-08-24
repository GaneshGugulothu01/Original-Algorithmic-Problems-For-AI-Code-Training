#!/usr/bin/env python3
import sys


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    b = data[1:]
    a = [0] * n
    a[0] = b[0]
    a[n - 1] = b[n - 2]
    for i in range(1, n - 1):
        a[i] = b[i - 1] & b[i]
    for i in range(n - 1):
        if (a[i] | a[i + 1]) != b[i]:
            print(-1)
            return
    print(" ".join(map(str, a)))


if __name__ == "__main__":
    main()
