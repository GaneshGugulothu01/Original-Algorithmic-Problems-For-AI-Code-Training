# Hack: wa_ignore_weights.cpp

```
4 4
1 2 1
2 3 1
3 4 1
1 4 100
```

Hop-BFS reaches 4 in one hop via the weight-100 road, then "coupons" a hop and may print 0.
True cost is 2 (three roads of weight 1, coupon one of them) or 0 if coupon the direct road — wait.

Coupon on 1->4 costs 0! AC answer is 0.

That's wrong for a hack. Need a graph where the 1-hop edge is NOT useful even with coupon... coupon on it is 0.

Any single edge 1->n with coupon gives 0. So I cannot have 1->n at all.

Better: 1->2 weight 1, 2->4 weight 1, 1->3 weight 100, 3->4 weight 100.
Hops: 1-2-4 is 2 hops, 1-3-4 is 2 hops. BFS cost 2, coupon hop -> 1.
AC: coupon nothing 2, or coupon a 100... path 1-2-4 with no coupon is 2. Coupon one of the 1s is 1. Same?

Need AC != hop-coupon.

1->2 w=1, 2->3 w=1, 3->4 w=1, 1->4 w=100. AC coupon on 1->4 = 0. Still 0.

To prevent coupon-to-zero via a direct edge, there should be no 1->n edge, and hop count should not equal true cost.

wa_ignore_weights prints max(0, hops-1). If hops=3, prints 2. If true cost is 3 (all weights 1, coupon one -> 2). They match!

So I need weights that differ from 1.

Path of 3 edges weight 5: hops=3, print 2. AC cost 10 (coupon one). WA=2.

```
4 3
1 2 5
2 3 5
3 4 5
```
AC = 10, WA hops-1 = 2.

And the existing 1->4 weight 100: AC coupon it = 0. Remove it.

I'll update generator hack_weighted_as_bfs and the md file.
