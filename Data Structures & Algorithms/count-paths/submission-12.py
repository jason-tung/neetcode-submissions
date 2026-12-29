class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # (m-1) + (n-1) moves, (m + n - 2)! / (n-1)! (m-1)!
        tot = 1
        for i in range(m + n - 2, m - 1, -1):
            tot *= i
        for i in range(1, n):
            tot //= i
        return tot