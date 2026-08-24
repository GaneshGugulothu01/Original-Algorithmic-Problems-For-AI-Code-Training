# B. One Free Toll

**Time limit:** 2 seconds (C++), 4 seconds (Python)
**Memory limit:** 256 MB

There are \(n\) cities and \(m\) **one-way** toll roads. Road \(i\) goes from \(u_i\) to \(v_i\) and costs \(w_i\).

You drive from city \(1\) to city \(n\). You hold **one coupon**: you may choose a single road and pay \(0\) for it, or you may unused the coupon.

Print the minimum possible total cost, or \(-1\) if city \(n\) is unreachable even with the coupon.

## Input

- Line 1: \(n\) \(m\) (\(2 \le n \le 10^5\), \(1 \le m \le 2 \cdot 10^5\))
- Then \(m\) lines: \(u\) \(v\) \(w\) (\(1 \le u, v \le n\), \(u \ne v\), \(1 \le w \le 10^9\))

Multiple roads between the same pair are allowed.

## Output

One integer.

## Examples

**Input**
```
4 4
1 2 5
2 4 5
1 3 100
3 4 1
```

**Output**
```
1
```

Use the coupon on `1 -> 3` and pay only `1` for `3 -> 4`. The uncouponed shortest path costs `10`.

**Input**
```
4 2
1 2 5
3 4 5
```

**Output**
```
-1
```

## Notes

Zeroing the heaviest edge of the **uncouponed shortest path** is not always optimal. Distances can exceed \(2^{31}-1\).
