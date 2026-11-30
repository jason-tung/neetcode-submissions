class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        best = [math.inf for _ in range(n)]
        pq = [(0, 0, src)]
        adj = defaultdict(list)
        for u,v,t in flights:
            adj[u].append((v,t))
        while pq:
            cost, steps, u = heapq.heappop(pq)
            if steps >= best[u]:
                continue
            if u == dst:
                return cost
            best[u] = steps
            for v,t in adj[u]:
                new_cost = cost + t
                if steps <= k and steps + 1 < best[v]:
                    heapq.heappush(pq, (new_cost, steps + 1, v))
        return -1