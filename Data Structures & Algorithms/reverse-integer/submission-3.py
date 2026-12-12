class Solution:
    def reverse(self, x: int) -> int:
        maxnum, minnum = -1 & 0x7fffffff, -2 ** 31
        res = 0
        while x:
            if(res > maxnum // 10 or res == maxnum // 10 and x % 10 >= maxnum % 10) or (res < int(minnum / 10) or res == int(minnum / 10) and x % -10 <= minnum % -10):
                return 0
            res = res * 10 + (x % 10 if x > 0 else x % -10)
            x = int(x / 10)
        return res