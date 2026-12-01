from collections import deque

def find_fire(arr):
    result = deque()
    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] == '*':
                result.append((i, j, 0))
    return result

def find_sg(arr):
    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] == '@':
                return (i, j, 0)
    return None

def fire_bfs(base_map, w, h):
    fire_map = [[0 for _ in range(w)] for _ in range(h)]

    fire_queue = find_fire(base_map)

    for i, j, time in fire_queue:
        fire_map[i][j] = 1
    
    while fire_queue:
        i, j, time = fire_queue.popleft()

        for i2, j2 in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 <= i2 < h and 0 <= j2 < w:
                if base_map[i2][j2] != '#' and fire_map[i2][j2] == 0:
                    fire_map[i2][j2] = time + 2
                    fire_queue.append((i2, j2, time + 1))
    return fire_map

def sg_bfs(base_map, w, h):
    fire_map = fire_bfs(base_map, w, h)

    sg_map = [[0 for _ in range(w)] for _ in range(h)]
    sg_queue = deque([find_sg(base_map)])

    for i, j, time in sg_queue:
        sg_map[i][j] = 1

    while sg_queue:
        i, j, time = sg_queue.popleft()

        if i == 0 or i == h - 1 or j == 0 or j == w - 1:
            return sg_map[i][j]

        for i2, j2 in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 <= i2 < h and 0 <= j2 < w:
                if base_map[i2][j2] != '#' and sg_map[i2][j2] == 0 and (fire_map[i2][j2] == 0 or fire_map[i2][j2] > time + 2):
                    sg_map[i2][j2] = time + 2
                    sg_queue.append((i2, j2, time + 1))
    return "IMPOSSIBLE"

for _ in range(int(input())):
    w, h = map(int, input().split())

    base_map = []

    for _ in range(h):
        base_map.append(input())
    print(sg_bfs(base_map, w, h))