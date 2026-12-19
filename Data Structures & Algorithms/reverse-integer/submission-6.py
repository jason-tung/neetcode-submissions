class Solution:
    def reverse(self, x: int) -> int:
        maxint,minint = -1&0x7fffffff, -2**31
        res = 0
        while x:
            if res > maxint // 10 or res == maxint // 10 and x % 10 > maxint % 10:
                return 0
            if res < int(minint / 10) or res == int(minint / 10) and x % -10 <= minint % -10:
                return 0 
            digit = x % 10 if x > 0 else x % -10
            res = res * 10 + digit
            x = int(x / 10)
        return res