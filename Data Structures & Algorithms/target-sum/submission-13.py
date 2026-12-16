class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = [defaultdict(int) for _ in nums]
        def sol(i, tot):
            if i == len(nums):
                return 1 if tot == target else 0
            if tot not in dp[i]:
                dp[i][tot] = sol(i+1, tot+nums[i]) + sol(i+1, tot-nums[i]) 
            return dp[i][tot]
        return sol(0, 0)