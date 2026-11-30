class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        dist =[math.inf] * n
        dist[src] = 0
        for _ in range(k+1):
            nxt_dist = [*dist]
            for u,v,t in flights:
                nxt_dist[v] = min(nxt_dist[v], dist[u] + t)
            dist = nxt_dist
        return dist[dst] if dist[dst] != math.inf else -1