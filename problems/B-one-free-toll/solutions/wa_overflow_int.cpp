#include <bits/stdc++.h>
using namespace std;
// Wrong: 32-bit distances.

const int INF = 2e9;

static vector<int> dijkstra(int n, const vector<vector<pair<int, int>>>& g, int src) {
    vector<int> dist(n + 1, INF);
    dist[src] = 0;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d != dist[u]) continue;
        for (auto [v, w] : g[u]) {
            if (d > INF - w) continue;
            int nd = d + w;
            if (nd < dist[v]) {
                dist[v] = nd;
                pq.push({nd, v});
            }
        }
    }
    return dist;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> g(n + 1), rg(n + 1);
    vector<array<int, 3>> edges;
    for (int i = 0; i < m; ++i) {
        int u, v, w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});
        rg[v].push_back({u, w});
        edges.push_back({u, v, w});
    }
    auto d1 = dijkstra(n, g, 1);
    auto dn = dijkstra(n, rg, n);
    int ans = d1[n];
    for (auto [u, v, w] : edges) {
        (void)w;
        if (d1[u] < INF && dn[v] < INF) ans = min(ans, d1[u] + dn[v]);
    }
    if (ans >= INF) cout << -1 << "\n";
    else cout << ans << "\n";
    return 0;
}
