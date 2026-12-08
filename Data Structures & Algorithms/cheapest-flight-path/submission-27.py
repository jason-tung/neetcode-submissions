class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        least_steps = [math.inf] * n
        adj = defaultdict(list)
        for u,v,t in flights:
            adj[u].append((v,t))
        pq = [(0, 0, src)]
        while pq:
            cost, steps, u = heapq.heappop(pq)
            if steps >= least_steps[u]:
                continue
            least_steps[u] = steps
            if u == dst:
                return cost
            if steps <= k:
                for v,t in adj[u]:
                    if least_steps[v] > steps + 1:
                        heapq.heappush(pq, (cost + t, steps + 1, v))
        return -1