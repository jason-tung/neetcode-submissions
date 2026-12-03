class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[-1] * (n+1) for _ in range(n)]
        def sol(i, j):
            if i == n:
                return 0
            if dp[i][j] == -1:
                if j == -1 or nums[i] > nums[j]:
                    dp[i][j] = max(1 + sol(i+1, i), sol(i+1,j))
                else:
                    dp[i][j] = sol(i+1, j)
            return dp[i][j]
        return sol(0,-1)