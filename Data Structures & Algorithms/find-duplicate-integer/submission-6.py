class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for k in nums:
            if nums[abs(k)] < 0:
                return abs(k)
            nums[abs(k)] *= -1
