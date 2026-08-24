# Hack: wa_overflow_int.cpp

```
4 3
1 2 1000000000
2 3 1000000000
3 4 1000000000
```

Official answer is `2000000000` (coupon one of the three roads).
32-bit accumulation of the no-coupon path `3e9` wraps or saturates and can beat the real answer.
