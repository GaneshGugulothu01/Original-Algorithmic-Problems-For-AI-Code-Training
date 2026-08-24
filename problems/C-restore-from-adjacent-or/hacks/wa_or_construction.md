# Hack: wa_or_construction.cpp

```
3
1 2
```

AND construction `1 0 2` is valid. OR construction sets the middle value to `1|2=3`, then `1|3=3 ≠ 1`, so this WA prints `-1` on a possible test.
