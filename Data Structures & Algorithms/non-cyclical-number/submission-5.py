class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()
        while True:
            new = 0
            visited.add(n)
            while n:
                new += (n % 10)**2
                n //= 10
            if new == 1:
                return True
            if new in visited:
                return False
            n = new