class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = []
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                xi,yi = points[i]
                xj,yj = points[j]
                dist = abs(xi-xj) + abs(yi-yj)
                adj.append((dist, i, j))
        adj.sort()
        anc, size = list(range(len(points))), [1] * len(points)
        def find(u):
            while u != anc[u]:
                anc[u] = anc[anc[u]]
                u = anc[u]
            return u
        def union(u,v):
            u,v = find(u), find(v)
            if u != v:
                if size[v] > size[u]:
                    u,v = v,u
                anc[v] = u
                size[u] += size[v]
                return True
            return False
        tot = 0
        for cost, i, j in adj:
            if union(i,j):
                tot += cost
        return tot