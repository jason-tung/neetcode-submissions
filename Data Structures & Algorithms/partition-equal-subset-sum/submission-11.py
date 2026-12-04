class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums) / 2
        if target % 1:
            return False
        target = int(target)
        dp = [False] * (target + 1)
        dp[0] = True
        for i in range(len(nums) - 1, -1, -1):
            nxt_dp = [*dp]
            for tot in range(target + 1):
                nxt_dp[tot] = dp[tot] or dp[tot - nums[i]]
            dp = nxt_dp
        return dp[target]

        