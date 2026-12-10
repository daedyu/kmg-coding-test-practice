from collections import deque

n, q = map(int, input().split())

arr = [[float('inf') for _ in range(n)] for _ in range(n)]

for i in range(n):
    arr[i][i] = 0
    tmp_arr = list(map(int, input().split()))
    for j in range(n):
        if tmp_arr[j] != 0:
            arr[i][j] = tmp_arr[j]

questions = []

for i in range(q):
    questions.append((i,) + tuple(map(int, input().split())))

questions.sort(key=lambda x: x[1])
questions = deque(questions)

result_arr = [-1] * q

while questions:
    num, c, s, e = questions[0]
    if c == 1:
        questions.popleft()
        if arr[s - 1][e - 1] != float('inf'):
            result_arr[num] = arr[s - 1][e - 1]
    else:
        break

for k in range(n):
    for i in range(n):
        for j in range(n):
            if i != j:
                arr[i][j] = min(arr[i][j], arr[i][k] + arr[k][j])
    while questions:
        num, c, s, e = questions[0]
        if c - 2 == k:
            questions.popleft()
            if arr[s-1][e-1] != float('inf'):
                result_arr[num] = arr[s-1][e-1]
        else:
            break

print(*result_arr, sep='\n')