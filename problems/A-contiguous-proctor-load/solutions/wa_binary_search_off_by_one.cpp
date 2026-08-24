#include <bits/stdc++.h>
using namespace std;
// Wrong: after while (r-l>1), print l instead of r.

static bool feasible(const vector<long long>& a, int k, long long cap) {
    int used = 1;
    long long cur = 0;
    for (long long x : a) {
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
    vector<long long> a(n);
    long long hi = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        hi += a[i];
    }
    long long l = 0, r = hi;
    while (r - l > 1) {
        long long m = (l + r) / 2;
        if (feasible(a, k, m)) r = m;
        else l = m;
    }
    cout << l << "\n";
    return 0;
}
