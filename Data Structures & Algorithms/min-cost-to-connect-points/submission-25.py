class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        res = 0
        best = [math.inf] * n
        best[0] = 0
        visited = set()
        for _ in range(n):
            i = min((i for i in range(n) if i not in visited), key=lambda i: best[i])
            res += best[i]
            visited.add(i)
            for j in range(n):
                if j not in visited:
                    best[j] = min(best[j], abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]))
        return res