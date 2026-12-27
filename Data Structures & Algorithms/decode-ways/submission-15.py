class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [-1] * n
        def sol(i):
            if i >= n:
                return 1
            if dp[i] == -1:
                if s[i] == "0":
                    dp[i] = 0
                elif i + 1 < n and (s[i] == "1" or s[i] == "2" and int(s[i+1]) <= 6):
                    dp[i] = sol(i+1) + sol(i+2)
                else:
                    dp[i] = sol(i+1)
            return dp[i]
        return sol(0)