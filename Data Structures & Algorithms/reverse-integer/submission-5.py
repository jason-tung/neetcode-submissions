class Solution:
    def reverse(self, x: int) -> int:
        max_int, min_int = -1 & 0x7fffffff, -2**31
        res = 0
        while x:
            too_big = res > 0 and (max_int // 10 < res or \
            max_int // 10 == res and x % 10 > max_int % 10)
            too_small = res < 0 and (int(min_int / 10) > res or \
            int(min_int / 10) == res and min_int % -10 > x % -10)
            if too_big or too_small:
                return 0
            digit = (x % 10 if x > 0 else x % -10)
            res = res * 10 + digit
            x = int(x / 10)
        return res