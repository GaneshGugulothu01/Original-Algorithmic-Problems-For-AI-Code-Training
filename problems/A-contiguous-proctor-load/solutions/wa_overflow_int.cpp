#include <bits/stdc++.h>
using namespace std;
// Wrong: 32-bit sums overflow when a_i is 1e9.

static bool feasible(const vector<int>& a, int k, int cap) {
    int used = 1;
    int cur = 0;
    for (int x : a) {
        if (x > cap) return false;
        if (cur + x <= cap) cur += x;
        else {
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
    vector<int> a(n);
    int lo = 0, hi = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        lo = max(lo, a[i]);
        hi += a[i];
    }
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (feasible(a, k, mid)) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << "\n";
    return 0;
}
