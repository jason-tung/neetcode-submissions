class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(set)
        for u,v in edges:
            adj[u].add(v)
            adj[v].add(u)
        visited = set()
        def dfs(i):
            visited.add(i)
            for j in adj[i]:
                if j in visited:
                    return False
                adj[j].remove(i)
                if not dfs(j):
                    return False
            return True
        return dfs(0) and len(visited) == n