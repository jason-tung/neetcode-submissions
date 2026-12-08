class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        best = [math.inf] * n
        best[src] = 0
        for _ in range(k + 1):
            nxt=[*best]
            for u,v,t in flights:
                nxt[v] = min(nxt[v], best[u] + t)
            best = nxt
        return best[dst] if best[dst] != math.inf else -1