#include <bits/stdc++.h>
using namespace std;
// Wrong: split into k blocks with lengths as equal as possible, ignore values.

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    long long ans = 0;
    int base = n / k, extra = n % k;
    int i = 0;
    for (int b = 0; b < k; ++b) {
        int len = base + (b < extra ? 1 : 0);
        long long s = 0;
        for (int t = 0; t < len; ++t) s += a[i++];
        ans = max(ans, s);
    }
    cout << ans << "\n";
    return 0;
}
