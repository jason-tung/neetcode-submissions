class Solution:
    def countSubstrings(self, s: str) -> int:
        def expand(i,j):
            tot = 0
            while i >= 0 and j < len(s) and s[i] == s[j]:
                tot += 1
                i -= 1
                j += 1
            return tot
        return sum(expand(i,i) + expand(i, i+1) for i in range(len(s)))