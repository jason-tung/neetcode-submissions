class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [-1] * n
        def sol(i):
            if i == n:
                return 1
            if dp[i] == -1:
                c = int(s[i])
                if c == 0:
                    dp[i] = 0
                else:
                    dp[i] = sol(i+1)
                    if i + 1 < n and (c == 1 or c == 2 and int(s[i+1]) <= 6):
                        dp[i] += sol(i+2)
            return dp[i]
        return sol(0)
