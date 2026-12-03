import sys
input = sys.stdin.readline

n = int(input())

if n == 1:
    print(input())
    exit()

arr = []
degree = []

for i in range(n):
    arr.append(list(map(int, input().split())))
    sums = sum(arr[i])
    if sums == 0 or sums % 2 != 0:
        print(-1)
        exit()
    degree.append(sums)

stack = [1]

result = []

while stack:
    k = stack[-1]

    if degree[k-1] == 0:
        result.append(stack.pop())
        continue

    for i in range(n):
        if arr[k-1][i] > 0:
            arr[k-1][i] -= 1
            arr[i][k-1] -= 1
            degree[k-1] -= 1
            degree[i] -= 1
            stack.append(i+1)
            break

print(*result[::-1], sep=' ')