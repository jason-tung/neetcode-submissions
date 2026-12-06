class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = dict()
        def sol(i, tot):
            if i == len(nums):
                return 1 if tot == target else 0
            if (i, tot) not in dp:
                dp[(i, tot)] = sol(i+1, tot + nums[i]) + sol(i+1, tot - nums[i])
            return dp[(i, tot)]
        return sol(0, 0)