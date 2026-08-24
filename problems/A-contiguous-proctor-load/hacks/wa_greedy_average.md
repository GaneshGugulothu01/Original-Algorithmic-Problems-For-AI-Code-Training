# Hack: wa_greedy_average.cpp

Input:
```
4 2
6 6 6 1
```

`sum/k = 9`. The greedy takes the first 6 (cannot add the next 6), leftover `6+6+1=13`, prints 13.
Optimal split `[6,6]` and `[6,1]`, maximum 12.
