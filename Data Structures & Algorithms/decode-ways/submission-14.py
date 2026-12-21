class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        two_ago, one_ago = 0, 1
        for i in range(n - 1, -1, -1):
            c = int(s[i])
            if c == 0:
                res = 0
            else:
                res = one_ago
                if i + 1 < n and (c == 1 or c == 2 and int(s[i+1]) <= 6):
                    res += two_ago
            one_ago, two_ago = res, one_ago
        return one_ago
