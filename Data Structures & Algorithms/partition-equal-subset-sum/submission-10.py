class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums) / 2
        if target % 1:
            return False
        target = int(target)
        dp = [[False] * (target + 1) for _ in range(len(nums) + 1)]
        dp[-1][0] = True
        for i in range(len(nums) - 1, -1, -1):
            for tot in range(target + 1):
                dp[i][tot] = dp[i+1][tot] or dp[i+1][tot - nums[i]]
        return dp[0][target]

        