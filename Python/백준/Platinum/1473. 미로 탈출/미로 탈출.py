from collections import deque

def get_rotate_value(i, j, m, board):
    return 1 & (board >> (m * i + j))

def rotate_board(i, j, board: int, n, m):
    for k in range(n):
        board ^= 1 << (m * k + j)

    for k in range(m):
        board ^= 1 << (i * m + k)
    return board

n, m = map(int, input().split())

arr = []

for _ in range(n):
    arr.append(input())

visited = set()
queue = deque()

queue.append((0, 0, 0, 0))
visited.add((0, 0, 0))

while queue:
    i, j, count, board = queue.popleft()
    if i == n - 1 and j == m - 1:
        print(count)
        exit()

    rotated_board = rotate_board(i, j, board, n, m)

    if (i, j, rotated_board) not in visited:
        visited.add((i, j, rotated_board))
        queue.append((i, j, count + 1, rotated_board))

    for ik, jk, rt in ((i - 1, j, 0), (i + 1, j, 0), (i, j - 1, 1), (i, j + 1, 1)):
        if 0 <= ik < n and 0 <= jk < m and (ik, jk, board) not in visited:
            if arr[i][j] == 'B' or (arr[i][j] == 'C' and get_rotate_value(i, j, m, board) == rt ^ 1) or (arr[i][j] == 'D' and get_rotate_value(i, j, m, board) == rt):
                continue

            if arr[ik][jk] == 'A':
                visited.add((ik, jk, board))
                queue.append((ik, jk, count+1, board))
            elif (arr[ik][jk] == 'C' and get_rotate_value(ik, jk, m, board) == rt) or (arr[ik][jk] == 'D' and get_rotate_value(ik, jk, m, board) == rt^1):
                visited.add((ik, jk, board))
                queue.append((ik, jk, count+1, board))

print(-1)