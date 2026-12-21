class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [-1] * n
        has_zero = 0
        def sol(i):
            if i == n:
                return 0
            if dp[i] == -1:
                c = int(s[i])
                if c == 0:
                    nonlocal has_zero
                    has_zero = True
                    dp[i] = 0
                else:
                    dp[i] = 0
                    next_is_zero = i + 1 < n and s[i+1] == "0"
                    if not next_is_zero:
                        dp[i] += sol(i+1)
                    if c <= 2 and next_is_zero:
                        dp[i] = sol(i+2)
                    elif i + 1 < n and (c == 1 or c == 2 and int(s[i+1]) <= 6):
                        if i+2 >= n or s[i+2] != '0':
                            dp[i] += 1 + sol(i+2)
                    elif next_is_zero:
                        has_zero = True
                        return 0
            return dp[i]
        res = 1 + sol(0)
        if has_zero:
            return 0
        return res
