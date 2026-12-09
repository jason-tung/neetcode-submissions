class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        d = defaultdict(int)
        d[0] = 1
        for n in nums:
            nxt = defaultdict(int)
            for m in d:
                nxt[m + n] += d[m]
                nxt[m - n] += d[m]
            d = nxt
        return d[target]