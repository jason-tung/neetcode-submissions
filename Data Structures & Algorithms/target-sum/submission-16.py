class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int)
        dp[0] = 1
        for n in nums:
            nxt = defaultdict(int)
            for m in dp:
                nxt[m+n] += dp[m]
                nxt[m-n] += dp[m]
            dp = nxt
        return dp[target]