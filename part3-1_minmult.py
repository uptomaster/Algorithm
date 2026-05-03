import numpy as np

def matrix_chain_order(d):
    n = len(d) - 1
    # 알고리즘 3.6: M과 P 배열 초기화 (1번 인덱스부터 사용)
    M = np.zeros((n + 1, n + 1), dtype=int)
    P = np.zeros((n + 1, n + 1), dtype=int)

    # diagonal은 대각선 방향으로 채우기 위한 변수 (구간 길이 - 1)
    for diagonal in range(1, n):
        for i in range(1, n - diagonal + 1):
            j = i + diagonal
            M[i][j] = 99999999  # 최솟값을 찾기 위해 큰 수로 초기화
            
            # k는 i부터 j-1까지 분할 지점 탐색
            for k in range(i, j):
                # 점화식: M[i][k] + M[k+1][j] + d[i-1]*d[k]*d[j]
                cost = M[i][k] + M[k+1][j] + d[i-1] * d[k] * d[j]
                
                if cost < M[i][j]:
                    M[i][j] = cost
                    P[i][j] = k
                    
    return M, P

# 문제 13번 차원 데이터: d0=10, d1=4, d2=5, d3=20, d4=2, d5=50
dimensions = [10, 4, 5, 20, 2, 50]

M_result, P_result = matrix_chain_order(dimensions)

# 결과 출력 (강의록 형태처럼 1번 인덱스부터 깔끔하게 출력)
print("--- [행렬 M: 최소 곱셈 횟수] ---")
print(M_result[1:, 1:])

print("\n--- [행렬 P: 최적 분할 지점 k] ---")
print(P_result[1:, 1:])

print(f"\n최종 최소 곱셈 횟수 (M[1][5]): {M_result[1][5]}")