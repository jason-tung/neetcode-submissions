class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int)
        dp[target] = 1
        for i in range(len(nums) - 1, -1, -1):
            nxt = defaultdict(int)
            for tot in dp:
                nxt[tot + nums[i]] += dp[tot]
                nxt[tot - nums[i]] += dp[tot]
            dp = nxt
        return dp[0]