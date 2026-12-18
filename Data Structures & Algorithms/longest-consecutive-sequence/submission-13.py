class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        chain = defaultdict(int)
        m = 0
        for n in nums:
            if not chain[n]:
                chain[n] = 1 + chain[n-1] + chain[n+1]
                chain[n - chain[n-1]] = chain[n]
                chain[n + chain[n+1]] = chain[n]
                m = max(m, chain[n])
        return m