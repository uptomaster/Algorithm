import itertools

INF = float('inf')

# 입력 행렬
W = [
    [0, 8, 13, 18, 20],
    [3, 0, 7, 8, 10],
    [4, 11, 0, 10, 7],
    [6, 6, 7, 0, 11],
    [10, 6, 2, 1, 0]
]

n = len(W)

# DP 테이블
dp = [[INF] * n for _ in range(1 << n)]
parent = [[-1] * n for _ in range(1 << n)]

print("===== Step 1: A = 공집합 =====")

# 초기값 (A = ∅)
for i in range(1, n):
    dp[1 << i][i] = W[i][0]
    print(f"D[v{i+1}][∅] = {W[i][0]}")

print("\n===== Step 2 ~ Step 4: 부분집합 확장 =====")

# 부분집합 크기별 진행
for size in range(2, n):
    print(f"\n--- |A| = {size} ---")
    
    for subset in itertools.combinations(range(1, n), size):
        mask = 0
        for s in subset:
            mask |= (1 << s)
        
        print(f"\nA = {tuple(f'v{x+1}' for x in subset)}")
        
        for j in subset:
            prev_mask = mask ^ (1 << j)
            min_cost = INF
            
            for k in subset:
                if k == j:
                    continue
                
                cost = W[j][k] + dp[prev_mask][k]
                
                print(f"  v{j+1} → v{k+1}: {W[j][k]} + {dp[prev_mask][k]} = {cost}")
                
                if cost < min_cost:
                    min_cost = cost
                    parent[mask][j] = k
            
            dp[mask][j] = min_cost
            print(f"  => D[v{j+1}][A] = {min_cost}")

print("\n===== Step 5: 최종 계산 =====")

full_mask = (1 << n) - 2  # v1 제외

min_cost = INF
last = -1

for i in range(1, n):
    cost = W[0][i] + dp[full_mask][i]
    print(f"v1 → v{i+1}: {W[0][i]} + {dp[full_mask][i]} = {cost}")
    
    if cost < min_cost:
        min_cost = cost
        last = i

print("\n===== 결과 =====")
print("최소 비용:", min_cost)

# 경로 복원
path = [0]
mask = full_mask
curr = last

while curr != -1:
    path.append(curr)
    next_city = parent[mask][curr]
    mask ^= (1 << curr)
    curr = next_city

path.append(0)
path.reverse()

print("최적 경로:", ' -> '.join(f'v{i+1}' for i in path))