import numpy as np

# 무한대 설정
INF = 999

def floyd2(n, W):
    # D는 가중치 행렬 W로 초기화, P는 0으로 초기화
    D = np.array(W)
    P = np.zeros((n, n), dtype=int)

    # 알고리즘 3.4 핵심 루프
    for k in range(n):        # 경유지 v_k (0~6)
        for i in range(n):    # 출발지 v_i
            for j in range(n): # 도착지 v_j
                if D[i][k] + D[k][j] < D[i][j]:
                    P[i][j] = k + 1  # 인덱스는 1부터 기록 (교수님 조건)
                    D[i][j] = D[i][k] + D[k][j]
    return D, P

# 실습 그래프 가중치 행렬 (7x7)
# 연결 없는 곳은 INF, 자기 자신은 0
graph_W = [
    [0, 4, INF, INF, INF, INF, INF],
    [INF, 0, INF, 2, INF, INF, INF],
    [INF, INF, 0, INF, INF, INF, INF],
    [INF, INF, INF, 0, 8, INF, INF],
    [INF, 5, 12, 1, 0, INF, INF],
    [INF, INF, INF, INF, INF, 0, INF],
    [INF, INF, INF, INF, INF, INF, 0]
]

D_result, P_result = floyd2(7, graph_W)

print("--- [행렬 D: 최단 거리] ---")
print(D_result)
print("\n--- [행렬 P: 가장 높은 중간 정점 인덱스] ---")
print(P_result)