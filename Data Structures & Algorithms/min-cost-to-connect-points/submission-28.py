def weight(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        best = [math.inf] * n
        visited = set()
        best[0] = 0
        res = 0
        for _ in range(n):
            cheap = min((i for i in range(n) if i not in visited), key=best.__getitem__)
            res += best[cheap]
            visited.add(cheap)
            for j in range(n):
                if j not in visited:
                    best[j] = min(best[j], weight(points[cheap], points[j]))
        return res