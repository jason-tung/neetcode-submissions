def weight(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        res = 0
        heap = [(0,0)]
        visited = set()
        while heap:
            price, i = heapq.heappop(heap)
            if i not in visited:
                res += price
                visited.add(i)
                for j in range(len(points)):
                    if j not in visited:
                        heapq.heappush(heap, (weight(points[i], points[j]), j))
        return res

                
        