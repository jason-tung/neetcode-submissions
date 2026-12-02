class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        res = 0
        best = [math.inf] * n
        best[0] = 0
        visited = set()
        for _ in range(n):
            cheapest = [math.inf, -1]
            for i,cost in enumerate(best):
                if i not in visited and cost < cheapest[0]:
                    cheapest[0], cheapest[1] = cost, i
            cost, i = cheapest
            res += cost
            visited.add(i)
            for j in range(n):
                if j not in visited:
                    best[j] = min(best[j], abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]))
        return res