# C. Restore From Adjacent OR

**Time limit:** 2 seconds (C++), 4 seconds (Python)
**Memory limit:** 256 MB

A hidden sequence of \(n\) integers \(a_1, \ldots, a_n\) (\(0 \le a_i < 2^{30}\)) was written down. You are given only the adjacent bitwise ORs:

\[
b_i = a_i \lor a_{i+1} \qquad (1 \le i \le n-1)
\]

Restore **any** valid sequence \(a\), or decide that no such sequence exists.

This output is **not unique**. A checker, not a file diff, must grade it.

## Input

- Line 1: integer \(n\) (\(2 \le n \le 2 \cdot 10^5\))
- Line 2: \(n-1\) integers \(b_1, \ldots, b_{n-1}\) (\(0 \le b_i < 2^{30}\))

## Output

- If impossible, print `-1`.
- Otherwise print \(n\) integers \(a_1, \ldots, a_n\) in range \([0, 2^{30})\).

Any \(a\) satisfying \(a_i \lor a_{i+1} = b_i\) for all \(i\) is accepted.

## Examples

**Input**
```
3
1 2
```

**Output**
```
1 0 2
```

Also accepted: `1 0 2` is the AND-greedy restoration of \(b=[1,2]\). Check: \(1\lor 0=1\), \(0\lor 2=2\).

**Input**
```
4
1 2 1
```

**Output**
```
-1
```

## Notes

Setting \(a_i = b_{i-1} \land b_i\) for interior positions is a standard construction. It must still be **verified**. Printing `-1` on a possible instance is wrong; printing an unverified construction on an impossible instance is also wrong.
