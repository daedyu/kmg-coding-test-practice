for _ in range(int(input())):
    n, m = map(int, input().split())
    arr = []

    for _ in range(n):
        temp = list(input())
        temp_result = 0
        for i in range(len(temp)):
            if temp[i] == '.':
                temp_result += (1 << (m - 1 - i))
        arr.append(temp_result)

    dp = [[-1] * (1 << m) for _ in range(n)]

    masks = []

    for i in range(1 << m):
        if i & (i << 1) == 0 and i & (i >> 1) == 0:
            masks.append(i)

    for i in range(n):
        for mask in masks:
            max_mask = 0
            max_v = 0
            if i > 0:
                for j in range(1 << m):
                    if dp[i-1][j] != -1:
                        if (mask & arr[i]) & (j << 1) == 0 and ((mask & arr[i]) << 1) & j == 0:
                            if (mask & arr[i]).bit_count() + dp[i-1][j] > max_v:
                                max_v = (mask & arr[i]).bit_count() + dp[i-1][j]
                                max_mask = mask
            else:
                if (mask & arr[i]).bit_count() > max_v:
                    max_v = (mask & arr[i]).bit_count()
                    max_mask = mask
            dp[i][max_mask] = max_v

    print(max(dp[-1]))