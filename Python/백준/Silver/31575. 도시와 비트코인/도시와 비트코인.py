from collections import deque

w, h = map(int, input().split())

arr = []

for _ in range(h):
    arr.append(input().replace(' ', ''))

queue = deque([(0, 0)])

visited = set()

while queue:
    i, j = queue.popleft()

    if (i, j) == (h - 1, w - 1):
        print('Yes')
        exit()

    for ik, jk in ((i, j + 1), (i + 1, j)):
        if (ik, jk) not in visited and 0 <= ik < h and 0 <= jk < w and arr[ik][jk] == '1':
            visited.add((ik, jk))
            queue.append((ik, jk))

print('No')