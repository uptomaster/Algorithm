def solve_obst():
    # 데이터 정의
    keys = ["CASE", "ELSE", "END", "IF", "OF", "THE"]
    p = [0, 0.05, 0.15, 0.05, 0.35, 0.05, 0.35]  # 인덱스 맞추기 위해 앞에 0 추가
    n = len(keys)

    # A[i][j]: i부터 j까지의 최적 비용
    # W[i][j]: i부터 j까지의 확률 합
    A = [[0] * (n + 2) for _ in range(n + 2)]
    W = [[0] * (n + 2) for _ in range(n + 2)]
    R = [[0] * (n + 2) for _ in range(n + 2)]

    # W matrix (확률 합) 미리 계산
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            W[i][j] = round(sum(p[i:j+1]), 2)

    # 대각선 초기화 (구간 길이 1)
    for i in range(1, n + 1):
        A[i][i] = p[i]
        R[i][i] = i

    # 구간 길이를 2부터 n까지 확장
    for diagonal in range(1, n):
        for i in range(1, n - diagonal + 1):
            j = i + diagonal
            
            # k값에 따른 최소 비용 찾기
            min_val = float('inf')
            best_root = -1
            
            for k in range(i, j + 1):
                # 점화식: A[i][k-1] + A[k+1][j] + W[i][j]
                val = round(A[i][k-1] + A[k+1][j] + W[i][j], 2)
                if val < min_val:
                    min_val = val
                    best_root = k
            
            A[i][j] = min_val
            R[i][j] = best_root

    print(f"최종 최소 평균 검색 비용: {A[1][6]:.2f}")
    print(f"최종 루트 Index: {R[1][6]} (Key: {keys[R[1][6]-1]})")

solve_obst()