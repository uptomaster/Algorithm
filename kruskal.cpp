#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

struct Edge {
    int u, v, w;
};

vector<Edge> edges = {
    {4,8,3},{8,9,4},{3,7,5},{6,10,6},
    {4,5,10},{9,10,12},{1,4,17},{3,4,18},
    {5,9,25},{5,6,28},{1,2,32},{2,5,45},{7,8,59}
};

int parent[11];

int find(int x) {
    if(parent[x] == x) return x;
    return parent[x] = find(parent[x]);
}

void unite(int a, int b) {
    a = find(a);
    b = find(b);
    if(a != b) parent[b] = a;
}

int main() {
    for(int i=1;i<=10;i++) parent[i]=i;

    sort(edges.begin(), edges.end(), [](Edge a, Edge b){
        return a.w < b.w;
    });

    int total = 0;

    cout << "Selected edges:\n";

    for(auto e : edges) {
        if(find(e.u) != find(e.v)) {
            unite(e.u, e.v);
            cout << "v" << e.u << "-v" << e.v << " (" << e.w << ")\n";
            total += e.w;
        }
    }

    cout << "Total cost = " << total << endl;
}