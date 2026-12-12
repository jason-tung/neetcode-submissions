class Solution:
    def isHappy(self, n: int) -> bool:
        def incr(n):
            new = 0
            while n:
                new += (n % 10)**2
                n //= 10
            return new
        slow = fast = n
        while True:
            if slow == 1:
                return True
            slow = incr(slow)
            fast = incr(incr(fast))
            if slow == fast:
                return slow == 1