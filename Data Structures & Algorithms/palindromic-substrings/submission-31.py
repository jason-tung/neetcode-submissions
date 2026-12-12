class Solution:
    def countSubstrings(self, s: str) -> int:  
        def expand(l, r):
            tot = 0
            while l >= 0 and r < len(s) and s[l] == s[r]:
                tot += 1
                l -= 1
                r += 1
            return tot
        return sum(expand(i,i) + expand(i,i+1) for i in range(len(s)))