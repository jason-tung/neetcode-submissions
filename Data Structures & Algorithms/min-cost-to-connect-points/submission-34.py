class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        best = [math.inf] * n
        best[0] = 0
        visited = set()
        tot = 0
        for _ in range(n):
            i = min((i for i in range(n) if i not in visited), key=best.__getitem__)
            visited.add(i)
            tot += best[i]
            xi, yi = points[i]
            for j in range(n):
                if i == j:
                    continue
                xj, yj = points[j]
                dist = abs(xi-xj) + abs(yi-yj)
                best[j] = min(best[j], dist)
        return tot
                
                
            
