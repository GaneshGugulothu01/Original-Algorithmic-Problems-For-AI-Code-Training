# Hack: wa_equal_length.cpp

Input:
```
4 2
1 1 1 9
```

Equal-length blocks have size 2+2: loads 2 and 10, answer 10.
Optimal: `[1,1,1]` and `[9]`, maximum 9.

The code never looks at values when choosing cut positions.
