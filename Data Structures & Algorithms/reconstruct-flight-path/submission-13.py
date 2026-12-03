class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        edges = defaultdict(list)
        res = []
        for a,b in tickets:
            edges[a].append(b)
        for a in edges:
            edges[a].sort(reverse=True)
        def dfs(i):
            while edges[i]:
                dfs(edges[i].pop())
            res.append(i)
            return res
        return dfs('JFK')[::-1]