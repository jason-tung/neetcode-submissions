class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r + 1) // 2
            if nums[m] < nums[l]:
                r = m - 1
            else:
                l = m
        return nums[(l + 1) % len(nums)]