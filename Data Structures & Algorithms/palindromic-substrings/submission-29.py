class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        tot = 0
        for ln in range(n):
            for i in range(n - ln):
                j = i + ln
                if s[i] == s[j] and (ln <= 1 or dp[i+1][j-1]):
                    dp[i][j] = True
                    tot += 1 
        return tot
