class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d = {}
        res = 0
        l = 0
        for r, c in enumerate(s):
            if c in d and d[c] + 1 > l:
                l = d[c] + 1
            d[c] = r
            res = max(res, r - l + 1)
        return res