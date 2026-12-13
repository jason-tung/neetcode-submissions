class Solution:
    def isHappy(self, n: int) -> bool:
        def incr(n):
            res = 0
            while n:
                res += (n%10)**2
                n //= 10
            return res
        slow = fast = n
        while True:
            slow, fast = incr(slow), incr(incr(fast))
            if slow == 1:
                return True
            if slow == fast:
                return False
            