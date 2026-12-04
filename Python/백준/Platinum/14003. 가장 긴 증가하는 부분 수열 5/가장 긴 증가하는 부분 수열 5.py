from bisect import bisect_left

n = int(input())

arr = list(map(int, input().split()))

dp = [arr[0]]
record = [0] * n

for i in range(1, n):
    bsi = bisect_left(dp, arr[i])
    if bsi == len(dp):
        dp.append(arr[i])
    else:
        dp[bsi] = arr[i]
    record[i] = bsi

backtrack = len(dp) - 1
result = []

for i in range(n-1, -1, -1):
    if record[i] == backtrack:
        result.append(arr[i])
        backtrack -= 1

print(len(result))
print(*reversed(result), sep=' ')