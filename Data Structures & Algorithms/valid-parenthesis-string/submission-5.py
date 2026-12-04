class Solution:
    def checkValidString(self, s: str) -> bool:
        dp = [[-1] * len(s) for _ in s]
        def sol(i, unclosed):
            if unclosed < 0 or unclosed > len(s) - i:
                return False
            if i == len(s):
                return not unclosed
            if dp[i][unclosed] == -1:
                if s[i] == "(":
                    dp[i][unclosed] = sol(i + 1, unclosed + 1)
                elif s[i] == ")":
                    dp[i][unclosed] = sol(i + 1, unclosed - 1)
                else:
                    dp[i][unclosed] = sol(i + 1, unclosed + 1) or sol(i + 1, unclosed - 1) or sol(i + 1, unclosed)
            return dp[i][unclosed]
        return sol(0,0)