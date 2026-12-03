class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        adj = defaultdict(list)
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        def dfs(i, p):
            visited.add(i)
            for j in adj[i]:
                if j != p:
                    if j in visited:
                        return False
                    if not dfs(j, i):
                        return False
                
            return True
        if not dfs(0, -1):
            return False
        return len(visited) == n
