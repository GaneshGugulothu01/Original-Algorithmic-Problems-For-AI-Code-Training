# Editorial — Restore From Adjacent OR

## Intended solution

Bit constraints are independent, but a global construction works:

- \(a_1 = b_1\)
- \(a_n = b_{n-1}\)
- \(a_i = b_{i-1} \land b_i\) for \(1 < i < n\)

Then **verify** \(a_i \lor a_{i+1} = b_i\) for every \(i\). If any check fails, answer `-1`.

Why the AND is maximal and sufficient: \(a_i\) is OR-ed into both \(b_{i-1}\) and \(b_i\), so every 1-bit of \(a_i\) must already sit in both neighbours. Using all such bits is the only candidate that can satisfy both ORs when a solution exists.

Multiple arrays can be valid (turning extra 1-bits off when both sides already supply them). The checker accepts any.

## Why each wrong solution fails

| Solution | Bug | Hack | Official | Wrong |
| --- | --- | --- | --- | --- |
| `wa_no_verify` | Construction without the OR check | `1 2 1` | -1 | `1 0 0 1` (invalid) |
| `wa_or_construction` | Interior \(a_i = b_{i-1} \lor b_i\) | `1 0 2` → b=`1 2` | e.g. `1 0 2` | `1 3 2` may fail check or differ; on `1 2` OR gives `1 3 2`, \(1\lor3=3\neq1\) WA |
| `wa_all_zero` | Always print zeros | `1 1` | possible nonzero | `0 0 0` |
| `wa_always_minus_one` | Always `-1` | possible instance | an array | `-1` |
| `tle_bit_dp` | Exponential / heavy bit DP | `tle_bait` | — | TLE |

## Checker contract

Do **not** compare to one golden `a`. Recompute possibility; if possible, verify the contestant's array against \(b\).
