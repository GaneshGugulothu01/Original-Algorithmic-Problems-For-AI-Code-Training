#include <bits/stdc++.h>
using namespace std;
// Wrong: fill the first blocks up to floor(sum/k), leftover becomes the last block.

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    long long total = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        total += a[i];
    }
    long long avg = total / k;
    long long ans = 0, cur = 0;
    int used = 1;
    for (int i = 0; i < n; ++i) {
        if (used < k && cur > 0 && cur + a[i] > avg) {
            ans = max(ans, cur);
            cur = a[i];
            ++used;
        } else {
            cur += a[i];
        }
    }
    ans = max(ans, cur);
    cout << ans << "\n";
    return 0;
}
