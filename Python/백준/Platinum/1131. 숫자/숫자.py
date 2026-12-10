import array

MAX_NUM = 3188646

a, b, k = map(int, input().split(' '))
dp = array.array('I', [0]) * 3188647

dp[1] = 1
dp[2] = 2
dp[3] = 3
dp[4] = 4

result = 0

for i in range(a, b + 1):
    if dp[i] != 0:
        result += dp[i]
        continue
    temp = i
    visited = [i]
    visited_set = {i}
    while True:
        tmp_result = 0
        while temp > 0:
            divide = temp % 10
            temp = temp // 10
            tmp_result += divide ** k
        if dp[tmp_result] != 0:
            min_number = dp[tmp_result]
            for rotate_i in range(len(visited) - 1, -1, -1):
                dp[visited[rotate_i]] = min(visited[rotate_i], min_number)
                min_number = dp[visited[rotate_i]]
            result += min_number
            break
        if tmp_result in visited_set:
            idx = visited.index(tmp_result)
            min_number = min(visited[idx:])
            for rotate_i in range(idx, len(visited)):
                dp[visited[rotate_i]] = min_number
            for rotate_i in range(idx - 1, -1, -1):
                min_number_2 = min(visited[rotate_i:idx])
                dp[visited[rotate_i]] = min(min_number, min_number_2)
            result += min(visited)
            break
        visited.append(tmp_result)
        visited_set.add(tmp_result)
        temp = tmp_result

print(result)