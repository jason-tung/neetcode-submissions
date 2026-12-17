class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        pq = [(0,0)]
        visited = set()
        tot = 0
        while pq:
            cost, node = heapq.heappop(pq)
            if node not in visited:
                visited.add(node)
                tot += cost
                if len(visited) == len(points):
                    return tot
                xi, yi = points[node]
                for j in range(len(points)):
                    if node == j:
                        continue
                    xj, yj = points[j]
                    dist = abs(xi-xj) + abs(yi-yj)
                    heapq.heappush(pq, (dist, j))
            