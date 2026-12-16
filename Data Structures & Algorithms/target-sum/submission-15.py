class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = [defaultdict(int) for _ in nums]
        dp[0][-nums[0]] += 1
        dp[0][nums[0]] += 1
        for i in range(1, len(nums)):
            for tot in dp[i-1]:
                dp[i][tot + nums[i]] += dp[i-1][tot]
                dp[i][tot - nums[i]] += dp[i-1][tot]
        return dp[-1][target]