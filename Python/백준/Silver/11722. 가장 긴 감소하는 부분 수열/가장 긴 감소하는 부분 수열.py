n = int(input())
arr = list(map(int, input().split()))

dp = [arr[0]]

def binary_search(arr, target):
    start, end = 0, len(arr)
    while start < end:
        mid = (start + end) // 2
        if arr[mid] <= target:
            end = mid
        else:
            start = mid + 1
    return end

for i in range(1, n):
    idx = binary_search(dp, arr[i])
    if idx == len(dp):
        dp.append(arr[i])
    else:
        dp[idx] = arr[i]

print(len(dp))