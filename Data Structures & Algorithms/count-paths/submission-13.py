class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # (m-1) + (n-1) moves, (m + n - 2)! / (n-1)! (m-1)!
        return math.factorial(m + n - 2) // math.factorial(n-1) // math.factorial(m-1)