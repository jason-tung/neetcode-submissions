class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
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
                    u,v = v,u
                anc[v] = u
                size[u] += size[v]
                return True
        for a,b in edges:
            if not union(a,b):
                return False
        return True

        
