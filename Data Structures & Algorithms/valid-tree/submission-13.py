class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        adj = defaultdict(set)
        in_counts = Counter()
        for a,b in edges:
            adj[a].add(b)
            adj[b].add(a)
            in_counts[a] += 1
            in_counts[b] += 1
        prune = [u for u in range(n) if in_counts[u] <= 1]
        solved = set()
        while prune:
            u = prune.pop()
            solved.add(u)
            if len(solved) == n:
                return True
            for v in adj[u]:
                in_counts[v] -= 1
                if in_counts[v] == 1:
                    prune.append(v)
        return len(solved) == n