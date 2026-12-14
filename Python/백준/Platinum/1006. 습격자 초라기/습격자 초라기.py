def get_min_dp(dp):
    for i in range(n_2):
        nt_i = (i + 1) % n_2
        dp[i + 1][0] = min(dp[i][0] + 2, dp[i +1][0], dp[i][1] + 1, dp[i][2] + 1, dp[i][3])
        if top[i] + bottom[i] <= w:
            dp[i + 1][0] = min(dp[i][0] + 1, dp[i + 1][0])
        if top[i] + top[nt_i] <= w:
            dp[i + 1][1] = min(dp[i][0] + 2, dp[i][2] + 1)
        if bottom[i] + bottom[nt_i] <= w:
            dp[i + 1][2] = min(dp[i][0] + 2, dp[i][1] + 1)
        if top[i] + top[nt_i] <= w and bottom[i] + bottom[nt_i] <= w:
            dp[i + 1][3] = min(dp[i][0] + 2, dp[i + 1][3])
    return dp

for _ in range(int(input())):
    n_2, w = map(int, input().split())
    
    top = list(map(int, input().split()))
    bottom = list(map(int, input().split()))
    
    dp = [[float('inf') for _ in range(4)] for _ in range(n_2 + 1)]
    dp[0][0] = 0
    a = get_min_dp(dp)[n_2][0]
    
    dp = [[float('inf') for _ in range(4)] for _ in range(n_2 + 1)]
    dp[0][1] = 0
    a = min(a, get_min_dp(dp)[n_2][1])
    
    dp = [[float('inf') for _ in range(4)] for _ in range(n_2 + 1)]
    dp[0][2] = 0
    a = min(a, get_min_dp(dp)[n_2][2])
    
    dp = [[float('inf') for _ in range(4)] for _ in range(n_2 + 1)]
    dp[0][3] = 0
    a = min(a, get_min_dp(dp)[n_2][3])
    
    print(a)