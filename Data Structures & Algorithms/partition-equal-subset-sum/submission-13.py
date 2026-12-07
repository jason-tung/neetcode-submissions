class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        target = sum(nums)
        if target%2:
            return False
        target//=2
        dp =[[-1] * (target + 1) for _ in nums]
        def sol(i, tot):
            if i == n or tot >= target:
                return tot == target
            if dp[i][tot] == -1:
                dp[i][tot] = sol(i+1,tot) or sol(i+1,tot+nums[i])
            return dp[i][tot]
        return sol(0, 0)