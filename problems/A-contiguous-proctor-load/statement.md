# A. Contiguous Proctor Load

**Time limit:** 2 seconds (C++), 4 seconds (Python)
**Memory limit:** 256 MB

An exam hall seats \(n\) students in one row of rooms numbered \(1 \ldots n\). Student \(i\) has \(a_i\) scripts. The institute hires **exactly** \(k\) proctors.

Each proctor is assigned a **contiguous** block of rooms. The \(k\) blocks are disjoint and cover every room. A proctor's *load* is the sum of \(a_i\) in their block.

Find the **minimum possible maximum load**.

## Input

- Line 1: two integers \(n\) and \(k\) (\(1 \le k \le n \le 2 \cdot 10^5\))
- Line 2: \(n\) integers \(a_1, \ldots, a_n\) (\(1 \le a_i \le 10^9\))

## Output

Print one integer: the minimum achievable maximum load.

## Examples

**Input**
```
5 2
1 2 3 4 5
```

**Output**
```
9
```

Split `[1,2,3]` (sum 6) and `[4,5]` (sum 9). No split has max load 8.

**Input**
```
1 1
5
```

**Output**
```
5
```

## Notes

A single \(a_i = 10^9\) already forces the answer to be at least \(10^9\). Sums of up to \(2 \cdot 10^5 \cdot 10^9\) do not fit in 32-bit integers.
