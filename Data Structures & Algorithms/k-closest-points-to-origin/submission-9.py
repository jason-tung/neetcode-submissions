class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dists = []
        n = len(points)
        for i in range(n):
            x1,y1 = points[i]
            dists.append((x1**2 + y1**2, i))
        heapq.heapify(dists)
        return [points[heapq.heappop(dists)[1]] for _ in range(k)]