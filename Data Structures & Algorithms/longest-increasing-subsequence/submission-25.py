class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [-1] * len(nums)
        m = 0
        def sol(i):
            if i == len(nums):
                return 0
            if dp[i] == -1:
                dp[i] = 1
                for j in range(i+1, len(nums)):
                    if nums[i] < nums[j]:
                        dp[i] = max(dp[i], 1 + sol(j))
                nonlocal m
                m = max(m, dp[i])
            return dp[i]
        for i in range(len(nums)):
            sol(i)
        return m