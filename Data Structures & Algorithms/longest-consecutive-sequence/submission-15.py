class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        visited = set()
        nums = set(nums)
        mx = 0
        for n in nums:
            if n in visited:
                continue
            if n-1 not in visited:
                visited.add(n)
            m = n + 1
            while m in nums:
                visited.add(m)
                m += 1
            mx = max(mx, m - n)
        return mx