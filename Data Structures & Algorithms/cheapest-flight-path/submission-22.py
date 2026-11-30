class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # cost, steps
        best = [[math.inf, math.inf] for _ in range(n)]
        pq = [(0, 0, src)]
        adj = defaultdict(list)
        for u,v,t in flights:
            adj[u].append((v,t))
        while pq:
            cost, steps, u = heapq.heappop(pq)
            if cost >= best[u][0] and steps >= best[u][1]:
                continue
            if u == dst:
                return cost
            best[u][0] = min(best[u][0], cost)
            best[u][1] = min(best[u][1], steps)
            for v,t in adj[u]:
                new_cost = cost + t
                if steps <= k and (best[v][0] > new_cost or best[v][1] > steps + 1):
                    heapq.heappush(pq, (new_cost, steps + 1, v))
        return best[dst][0] if best[dst][0] != math.inf else -1