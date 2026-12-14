class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums)
        if target % 2:
            return False
        target //= 2
        dp = set([0])
        for i in range(len(nums)):
            dp2 = set(dp)
            for amount in dp:
                if amount + nums[i] == target:
                    return True
                elif amount + nums[i] < target:  
                    dp2.add(amount + nums[i])
            dp = dp2
        return target in dp