#include <bits/stdc++.h>
using namespace std;

static bool feasible(const vector<long long>& a, int k, long long cap) {
    int used = 1;
    long long cur = 0;
    for (long long x : a) {
        if (x > cap) return false;
        if (cur + x <= cap) {
            cur += x;
        } else {
            ++used;
            cur = x;
            if (used > k) return false;
        }
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    long long lo = 0, hi = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        lo = max(lo, a[i]);
        hi += a[i];
    }
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (feasible(a, k, mid)) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << "\n";
    return 0;
}
