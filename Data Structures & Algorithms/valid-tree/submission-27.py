class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        adj = defaultdict(set)
        for a,b in edges:
            adj[a].add(b)
            adj[b].add(a)
        visited = set()
        def dfs(u, parent):
            if u in visited:
                return False
            visited.add(u)
            for v in adj[u]:
                if v == parent:
                    continue
                if v in visited or not dfs(v, u):
                    return False
            return True
        return dfs(0, -1) and len(visited) == n 
        