class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[-1] * (n+1) for _ in range(n)]
        # i is index of nums
        # j is the index of the maximal element we've seen so far
        def sol(i, j):
            if i == n:
                return 0
            if j == -1 or dp[i][j] == -1:
                if j == -1 or nums[j] < nums[i]:
                    dp[i][j] = max(sol(i+1,j), 1 + sol(i+1,i))
                else:
                    dp[i][j] = sol(i+1,j)
            return dp[i][j]
        return sol(0,-1)
            

        
