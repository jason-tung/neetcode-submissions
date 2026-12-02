class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for i in range(1, m):
            nxt = [*dp]
            for j in range(1, n):
                nxt[j] = dp[j] + nxt[j-1]
            dp = nxt
        return dp[-1]