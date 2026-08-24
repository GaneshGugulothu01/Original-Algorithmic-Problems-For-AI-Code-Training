# Hack: wa_undirected.cpp

```
3 3
1 2 100
2 3 100
3 1 1
```

Directed: only `1 -> 2 -> 3` cost 200, coupon one road cost 100.
If reverse edges are added, `1 <- 3` becomes a cheap coupon path of cost 0 or 1.
