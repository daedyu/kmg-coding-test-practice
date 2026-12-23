import sys
input = sys.stdin.buffer.readline

for _ in range(int(input())):
    n = int(input())
    arr = list(map(int, input().split()))
    visited = [False for _ in range(n)]
    result = 0

    def dfs(i):
        global result
        path = []
        path_value = dict()
        stack = i
        tmp = 0
        while not visited[stack]:
            path_value[stack] = tmp
            visited[stack] = True
            path.append(stack + 1)
            stack = arr[stack] - 1
            tmp += 1

        if path_value.get(stack) is not None:
            result += len(path[:path_value[stack]])
        else:
            result += len(path)

    for i in range(n):
        if not visited[i]:
            dfs(i)

    print(result)