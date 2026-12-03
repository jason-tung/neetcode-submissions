def weight(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = set()
        pq = [(0,0)]
        tot = 0
        while pq:
            cost, i = heapq.heappop(pq)
            if i not in visited:
                tot += cost
                visited.add(i)
                for j in range(n):
                    if j not in visited:
                        heapq.heappush(pq, (weight(points[i], points[j]), j))
        return tot