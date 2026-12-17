from bisect import bisect_left, bisect_right
from math import isqrt

n = int(input())

arr = []

for _ in range(n):
    arr.append(tuple(map(int, input().split())))

arr.sort()

def divide(arr):
    if len(arr) <= 3:
        min_dist = float('inf')
        for x1, y1 in arr:
            for x2, y2 in arr:
                if (x1, y1) != (x2, y2):
                    min_dist = min(min_dist, (x2 - x1) ** 2 + (y2 - y1) ** 2)
        return min_dist

    mid = len(arr) // 2

    left_dist = divide(arr[:mid])
    right_dist = divide(arr[mid:])

    min_dist = min(left_dist, right_dist)

    range_arr = [
        (x, y) for x, y in arr
        if (x - arr[mid][0]) ** 2 < min_dist
    ]

    range_arr.sort(key=lambda x: x[1])

    for i in range(len(range_arr)):
        for j in range(i + 1, len(range_arr)):
            if (range_arr[i][1] - range_arr[j][1]) ** 2 >= min_dist:
                break
            min_dist = min(min_dist, (range_arr[j][0] - range_arr[i][0]) ** 2 + (range_arr[j][1] - range_arr[i][1]) ** 2)

    return min_dist

print(divide(arr))