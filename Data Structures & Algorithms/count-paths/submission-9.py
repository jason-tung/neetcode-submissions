class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        a,b = m - 1, n - 1
        return math.factorial(a+b)//(math.factorial(a))//math.factorial(b)