class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = [(x**2+y**2, x, y) for x,y in points]
        heapq.heapify(h)
        return [heapq.heappop(h)[1:] for _ in range(k)]