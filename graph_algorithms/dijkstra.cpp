#include <bits/stdc++.h>
using namespace std;

int main(){
    int n = 5;
    vector<vector<pair<int,int>>> g(n);
    auto add=[&](int u,int v,int w){ g[u].push_back({v,w}); g[v].push_back({u,w}); };
    add(0,1,2); add(1,2,3); add(0,3,6); add(3,4,1); add(2,4,5);

    vector<int> dist(n, 1e9); dist[0]=0;
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;
    pq.push({0,0});
    while(!pq.empty()){
        auto [d,u]=pq.top(); pq.pop();
        if(d!=dist[u]) continue;
        for(auto [v,w]: g[u]){
            if(dist[v] > d + w){
                dist[v] = d + w;
                pq.push({dist[v], v});
            }
        }
    }
    for(int i=0;i<n;i++) cout << "dist[0->" << i << "]=" << dist[i] << "\\n";
    return 0;
}
