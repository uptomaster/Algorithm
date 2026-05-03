def partition(low, high, S):
    pivotitem = S[low]
    j = low
    for i in range(low + 1, high + 1):
        if S[i] < pivotitem:
            j += 1
            S[i], S[j] = S[j], S[i]
    pivotpoint = j
    S[low], S[pivotpoint] = S[pivotpoint], S[low]
    return pivotpoint

def quicksort(low, high, S):
    if high > low:
        pivotpoint = partition(low, high, S)
        print(f"확정 Pivot: {S[pivotpoint]:>3} | 단계별 배열: {S}")
        quicksort(low, pivotpoint - 1, S)
        quicksort(pivotpoint + 1, high, S)

S = [123, 34, 189, 56, 150, 12, 9, 240]
print(f"초기 상태: {S}\n" + "-"*50)
quicksort(0, len(S) - 1, S)
print("-"*50 + f"\n최종 결과: {S}")