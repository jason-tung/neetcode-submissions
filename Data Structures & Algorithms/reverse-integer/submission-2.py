class Solution:
    def reverse(self, x: int) -> int:
        is_neg = x < 0
        maxnum, minnum = -1 & 0x7fffffff, -2 ** 31
        res = 0
        while x:
            if not is_neg and (res > maxnum // 10 or res == maxnum // 10 and x % 10 >= maxnum % 10) or is_neg and (res < int(minnum / 10) or res == int(minnum / 10) and x % 10 <= minnum % 10):
                return 0
            dig = x % 10 if not is_neg else (x-1) % 10 - 9
            res = res * 10 + dig
            x = int(x / 10)

        return res