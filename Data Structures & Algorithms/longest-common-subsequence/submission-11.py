class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [0] * (n+1)
        for i in range(m - 1, -1, -1):
            nxt = [*dp]
            for j in range(n - 1, -1, -1):
                if text1[i] == text2[j]:
                    nxt[j] = 1 + dp[j+1]
                else:
                    nxt[j] = max(dp[j], nxt[j+1])
            dp = nxt
        return dp[0]

