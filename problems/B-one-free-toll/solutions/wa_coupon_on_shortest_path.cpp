#include <bits/stdc++.h>
using namespace std;
// Wrong: compute one shortest path, zero its heaviest edge.

const long long INF = (1LL << 62);

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> g(n + 1);
    for (int i = 0; i < m; ++i) {
        int u, v, w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});
    }
    vector<long long> dist(n + 1, INF);
    vector<int> par(n + 1, -1), par_w(n + 1, 0);
    dist[1] = 0;
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    pq.push({0, 1});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d != dist[u]) continue;
        for (auto [v, w] : g[u]) {
            if (dist[v] > d + w) {
                dist[v] = d + w;
                par[v] = u;
                par_w[v] = w;
                pq.push({dist[v], v});
            }
        }
    }
    if (dist[n] >= INF / 2) {
        cout << -1 << "\n";
        return 0;
    }
    int mx = 0;
    for (int v = n; v != 1; v = par[v]) mx = max(mx, par_w[v]);
    cout << dist[n] - mx << "\n";
    return 0;
}
