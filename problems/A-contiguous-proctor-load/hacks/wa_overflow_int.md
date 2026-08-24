# Hack: wa_overflow_int.cpp

Input:
```
3 1
1000000000 1000000000 1000000000
```

The only block sum is `3e9`, which does not fit in 32-bit `int`. Binary search bounds wrap, so the printed value is not `3000000000`.
