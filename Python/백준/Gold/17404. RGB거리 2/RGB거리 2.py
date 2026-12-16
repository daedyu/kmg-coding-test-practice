n = int(input())

def get_color(dp, arr):
    for i in range(n):
        for j in range(3):
            dp[i+1][j] = min(dp[i][(j + 1) % 3], dp[i][(j + 2) % 3]) + arr[(i+1) % n][j]
    return dp

arr = []

for _ in range(n):
    arr.append(list(map(int, input().split())))

dp = [[float('inf') for _ in range(3)] for _ in range(n + 1)]
dp[0][0] = 0
result = get_color(dp, arr)[-1][0]
dp = [[float('inf') for _ in range(3)] for _ in range(n + 1)]
dp[0][1] = 0
result = min(result, get_color(dp, arr)[-1][1])
dp = [[float('inf') for _ in range(3)] for _ in range(n + 1)]
dp[0][2] = 0
result = min(result, get_color(dp, arr)[-1][2])
print(result)