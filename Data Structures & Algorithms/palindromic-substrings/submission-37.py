class Solution:
    def countSubstrings(self, s: str) -> int:
        tot = 0

        def expand(i,j):
            tot = 0
            while i>=0 and j < len(s) and s[i] == s[j]:
                tot += 1
                i -=1
                j += 1
            return tot
        for i in range(len(s)):
            tot += expand(i, i)
        for i in range(len(s) - 1):
            tot += expand(i, i+1)
        return tot
        