class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums)
        if target % 2:
            return False
        target //= 2
        dp = [False] * (target + 1)
        dp[0] = True
        for i in range(len(nums)):
            for amount in range(target, -1, -1):
                if amount - nums[i] >= 0 and dp[amount - nums[i]]:
                    dp[amount] = True
        return dp[target]