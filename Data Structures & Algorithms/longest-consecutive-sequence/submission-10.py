class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        m = 0
        nums = set(nums)
        for k in nums:
            if k - 1 not in nums:
                j = k + 1
                while j in nums:
                    j += 1
                m = max(m, j - k)
        return m
                