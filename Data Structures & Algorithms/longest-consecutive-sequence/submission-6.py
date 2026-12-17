class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        m = i = 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j] == nums[j+1] - 1:
                j += 1
            m = max(m, j - i + 1)
            i = j + 1
        return m