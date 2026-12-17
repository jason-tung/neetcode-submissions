class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        chain_len = defaultdict(int)
        m = 0
        for n in nums:
            if chain_len[n]:
                continue
            chain_len[n] = chain_len[n-1] + chain_len[n+1] + 1
            chain_len[n - chain_len[n-1]] = chain_len[n]
            chain_len[n + chain_len[n+1]] = chain_len[n]
            m = max(m, chain_len[n])
        return m