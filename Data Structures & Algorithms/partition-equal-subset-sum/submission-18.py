class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums)
        if target % 2:
            return False
        target //= 2
        dp = defaultdict(bool)
        def sol(i, tot):
            if tot >= target or i == len(nums):
                return tot == target 
            if (i, tot) not in dp:
                dp[(i, tot)] = sol(i + 1, tot) or sol(i + 1, tot + nums[i])
            return dp[(i, tot)]
        return sol(0,0)