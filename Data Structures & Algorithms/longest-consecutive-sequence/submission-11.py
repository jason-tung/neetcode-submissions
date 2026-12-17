class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        chain_len = {}
        m = 0
        for n in nums:
            if n in chain_len:
                continue
            if n-1 in chain_len:
                chain_len[n] = chain_len[n-1] + 1
            else:
                chain_len[n] = 1
            if n + 1 in chain_len:
                chain_len[n] += chain_len[n+1]
            if n-1 in chain_len:
                prior_len = chain_len[n-1]
                chain_len[n - prior_len] = chain_len[n]
            if n+1 in chain_len :
                next_len = chain_len[n+1]
                chain_len[n + next_len] = chain_len[n]
            m = max(m, chain_len[n])
        return m