class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d = {}
        res = 0
        l = 0
        for r, c in enumerate(s):
            if c in d:
                l = max(d[c] + 1, l)
            d[c] = r
            res = max(res, r - l + 1)
            # res = max(res, len(d))
        return res