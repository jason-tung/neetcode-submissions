class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        best = [-math.inf] * 3
        for trip in triplets:
            if all(trip[i] <= target[i] for i in range(3)):
                for i in range(3):
                    best[i] = max(best[i], trip[i])
        return tuple(best) == tuple(target)