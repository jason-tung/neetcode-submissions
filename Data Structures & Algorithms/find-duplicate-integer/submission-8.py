class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            target = abs(nums[i])
            if nums[target] < 0:
                return target
            nums[target] *= -1
        