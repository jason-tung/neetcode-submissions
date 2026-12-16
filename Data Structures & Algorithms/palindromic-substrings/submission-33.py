class Solution:
    def countSubstrings(self, s: str) -> int:
        dp = defaultdict(bool)
        n = len(s)
        tot = 0
        for increment in range(n):
            for i in range(n - increment):
                j = i + increment
                if s[i] == s[j]:
                    if j - i <= 1:
                        dp[(i,j)] = True
                        tot += 1
                    elif dp[(i + 1, j - 1)]:
                        dp[(i,j)] = True
                        tot += 1
        return tot