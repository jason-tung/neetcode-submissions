class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        tot = 0
        for increment in range(n):
            for i in range(n - increment):
                if s[i] == s[i+increment] and (increment <= 1 or dp[i+1][i+increment-1]):
                    tot += 1
                    dp[i][i+increment] = True
        return tot
        