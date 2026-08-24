#include <bits/stdc++.h>
using namespace std;
// Wrong: ignore weights, BFS by hops, then pretend coupon removes one hop.

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < m; ++i) {
        int u, v, w;
        cin >> u >> v >> w;
        (void)w;
        g[u].push_back(v);
    }
    vector<int> dist(n + 1, -1);
    queue<int> q;
    dist[1] = 0;
    q.push(1);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : g[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
    }
    if (dist[n] == -1) cout << -1 << "\n";
    else cout << max(0, dist[n] - 1) << "\n";  // "coupon" = one free hop
    return 0;
}
