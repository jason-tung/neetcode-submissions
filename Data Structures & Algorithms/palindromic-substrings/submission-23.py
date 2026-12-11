class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        tot = 0
        for ln in range(n):
            for i in range(n - ln):
                j = i + ln
                if ln == 0 or ln == 1 and j < len(s) and s[i] == s[j]:
                    dp[i][j] = True
                    tot += 1
                    continue
                if j < len(s):
                    if s[i] == s[j]:
                        if dp[i+1][j-1]:
                            dp[i][j] = True
                            tot += 1
        return tot