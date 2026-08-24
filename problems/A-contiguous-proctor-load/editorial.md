# Editorial — Contiguous Proctor Load

## Intended solution

The predicate "can we cover the row with at most \(k\) contiguous blocks, each summing to \(\le X\)?" is monotonic in \(X\). Binary search \(X\) on \([\max a_i, \sum a_i]\). For a candidate \(X\), scan left to right and open a new block whenever adding the next student would exceed \(X\). Need \(O(n)\) per check, \(O(n \log \sum a)\) overall.

Lower bound \(\max a_i\) is mandatory: a block cannot be smaller than its heaviest student.

Use 64-bit integers. Python is fine at \(n \le 2 \cdot 10^5\).

## Why each wrong solution fails

| Solution | Bug | Hacking input | Official | Wrong output |
| --- | --- | --- | --- | --- |
| `wa_equal_length` | Splits by **count**, not by load | `4 2 / 1 1 1 9` | 9 | 10 |
| `wa_greedy_average` | Fills the first block up to \(\lfloor\sum / k\rfloor\) | `4 2 / 6 6 6 1` | 12 | 13 |
| `wa_binary_search_off_by_one` | Prints the lower pointer after `while (r-l>1)` | `1 1 / 5` | 5 | 4 |
| `wa_overflow_int` | 32-bit sum | `3 1 / 1e9 1e9 1e9` | 3000000000 | overflow / WA |
| `tle_n2_dp` | \(O(n^2 k)\) DP | generated `tle_bait` | — | TLE |

## Proof sketch of the greedy check

If a feasible partition into \(\le k\) blocks of sum \(\le X\) exists, the left-greedy partition also has \(\le k\) blocks: delaying a cut never reduces the number of blocks needed later, and taking a cut as late as possible is optimal for this predicate.
