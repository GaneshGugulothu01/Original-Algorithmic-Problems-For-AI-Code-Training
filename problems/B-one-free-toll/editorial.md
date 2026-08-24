# Editorial — One Free Toll

## Intended solution

Dijkstra from \(1\) on the original digraph, Dijkstra from \(n\) on the reversed digraph.

- No coupon: `dist1[n]`
- Coupon on edge \(u \to v\): `dist1[u] + distn[v]` (the edge itself is free)

Take the min over all edges, or \(-1\) if infinite. \(O((n+m)\log n)\).

State Dijkstra `(vertex, coupon_used)` also works; the two-Dijkstra form makes the coupon scan easy to audit.

## Why each wrong solution fails

| Solution | Bug | Hacking input | Official | Typical WA |
| --- | --- | --- | --- | --- |
| `wa_coupon_on_shortest_path` | Zero the max edge **on the shortest path only** | see `hacks/` | 1 | 10 |
| `wa_undirected` | Treats roads as two-way | reverse cheap edge | 200 | 1 |
| `wa_overflow_int` | 32-bit distances | two `1e9` edges | 1000000000 (coupon one) | overflow |
| `wa_ignore_weights` | BFS by hops | 3 cheap hops vs 1 expensive hop | 3 | 100 |
| `tle_floyd` | \(O(n^3)\) | `tle_bait` n=80 | — | TLE |

## Why shortest-path coupon fails

A long expensive edge that is **not** on the shortest path can be deleted by the coupon, unlocking a cheap remainder. The shortest path may consist of medium edges, so zeroing one of them is worse.
