#include <iostream>
#include <vector>
using namespace std;

#define INF 1000000000

int main() {
    int n = 10;

    // 인접 행렬 (1~10 사용)
    int graph[11][11] = {0};

    // 문제 7 그래프 (양방향 간선)
    graph[4][8] = graph[8][4] = 3;
    graph[8][9] = graph[9][8] = 4;
    graph[3][7] = graph[7][3] = 5;
    graph[6][10] = graph[10][6] = 6;
    graph[4][5] = graph[5][4] = 10;
    graph[9][10] = graph[10][9] = 12;
    graph[1][4] = graph[4][1] = 17;
    graph[3][4] = graph[4][3] = 18;
    graph[5][9] = graph[9][5] = 25;
    graph[5][6] = graph[6][5] = 28;
    graph[1][2] = graph[2][1] = 32;
    graph[2][5] = graph[5][2] = 45;
    graph[7][8] = graph[8][7] = 59;

    vector<int> dist(11, INF);
    vector<bool> visited(11, false);

    int start = 4;
    dist[start] = 0;

    for (int i = 1; i <= n; i++) {
        int minDist = INF;
        int u = -1;

        // 방문하지 않은 정점 중 최소 거리 선택
        for (int j = 1; j <= n; j++) {
            if (!visited[j] && dist[j] < minDist) {
                minDist = dist[j];
                u = j;
            }
        }

        // 선택된 정점 방문 처리
        visited[u] = true;

        // 인접 정점 거리 갱신 (Relaxation)
        for (int v = 1; v <= n; v++) {
            if (graph[u][v] != 0 && !visited[v]) {
                if (dist[v] > dist[u] + graph[u][v]) {
                    dist[v] = dist[u] + graph[u][v];
                }
            }
        }
    }

    // 결과 출력
    cout << "Shortest distances from v4:\n";
    for (int i = 1; i <= n; i++) {
        cout << "v" << i << " = " << dist[i] << endl;
    }

    return 0;
}