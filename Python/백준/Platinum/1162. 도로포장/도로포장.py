import heapq

n, m, k = map(int, input().split())

edges = dict()

for _ in range(m):
    start, end, weight = map(int, input().split())
    edges[start] = edges.get(start, []) + [(end, weight)]
    edges[end] = edges.get(end, []) + [(start, weight)]

heap = [(0, 0, 1)]
heapq.heapify(heap)

dp = [[float('inf') for _ in range(k + 1)] for _ in range(n)]

visited = set()

while heap:
    cost, have, node = heapq.heappop(heap)
    if (have, node) in visited:
        continue
    visited.add((have, node))
    for next_node, weight in edges[node]:
        if have < k:
            u = dp[next_node-1][have + 1]
            dp[next_node-1][have + 1] = min(u, cost)
            if u != dp[next_node-1][have + 1]:
                heapq.heappush(heap, (dp[next_node-1][have + 1], have + 1, next_node))
        u = dp[next_node-1][have]
        dp[next_node-1][have] = min(u, cost + weight)
        if u != dp[next_node-1][have]:
            heapq.heappush(heap, (dp[next_node-1][have], have, next_node))

print(min(dp[-1]))