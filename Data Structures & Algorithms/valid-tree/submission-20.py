class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        adj = defaultdict(set)
        for u,v in edges:
            adj[u].add(v)
            adj[v].add(u)
        visited = set()
        def dfs(i, paren):
            visited.add(i)
            for j in adj[i]:
                if j == paren:
                    continue
                if j in visited:
                    return False
                if not dfs(j, i):
                    return False
            return True
        for i in range(n):
            if i not in visited:
                if not dfs(i, None):
                    return False
        return True