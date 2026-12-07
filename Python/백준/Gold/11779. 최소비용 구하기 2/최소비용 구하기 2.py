import heapq

n = int(input())
m = int(input())

bus = dict()

for _ in range(m):
    start, end, cost = map(int, input().split())
    bus[start] = bus.get(start, []) + [(cost, end)]

start, end = map(int, input().split())

heap = [(0, start)]
dijkstra = [float('inf')] * n

dijkstra[start-1] = 0

heapq.heapify(heap)

visited = set()

record = [0] * n

while heap:
    cost, u = heapq.heappop(heap)
    if u in visited:
        continue
    visited.add(u)
    for u_cost, u_end in bus.get(u, []):
        k = dijkstra[u_end-1]
        dijkstra[u_end-1] = min(dijkstra[u_end-1], dijkstra[u-1] + u_cost)
        if k != dijkstra[u_end-1]:
            record[u_end-1] = u
            heapq.heappush(heap, (dijkstra[u_end-1], u_end))

result = [end]

while True:
    k = record[result[-1]-1]
    result.append(k)
    if k == start:
        break

print(dijkstra[end-1])
print(len(result))
print(*reversed(result), sep=' ')