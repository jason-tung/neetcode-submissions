def weight(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        anc, size = list(range(n)), [1] * n
        def find(u):
            while u != anc[u]:
                anc[u] = anc[anc[u]]
                u = anc[u]
            return u
        def union(u,v):
            u,v = find(u), find(v)
            if u != v:
                if size[u] < size[v]:
                    u,v = v, u
                anc[v] = u
                size[u] += v
                return True
        edges = []
        for i in range(n):
            for j in range(i+1,n):
                edges.append((weight(points[i], points[j]), i, j))
        edges.sort()
        res = 0
        for w,u,v in edges:
            if union(u,v):
                res += w
        return res