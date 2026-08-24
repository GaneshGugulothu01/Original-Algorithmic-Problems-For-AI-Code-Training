#include <bits/stdc++.h>
using namespace std;
// Wrong: claim every instance is impossible.

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> b(n - 1);
    for (int i = 0; i < n - 1; ++i) cin >> b[i];
    cout << -1 << "\n";
    return 0;
}
