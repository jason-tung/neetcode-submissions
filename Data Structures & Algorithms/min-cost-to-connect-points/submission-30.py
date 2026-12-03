def weight(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        prices = [math.inf] * n
        prices[0] = 0
        tot = 0
        for _ in range(n):
            cheapest = min((i for i in range(n) if not visited[i]), key=prices.__getitem__)
            tot += prices[cheapest]
            visited[cheapest] = True
            for other in range(n):
                if not visited[other]:
                    prices[other] = min(prices[other], weight(points[cheapest], points[other]))
        return tot