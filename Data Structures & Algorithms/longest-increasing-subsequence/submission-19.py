from bisect import bisect_left
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res = []
        for n in nums:
            k = bisect_left(res, n)
            if k == len(res):
                res.append(n)
            else:
                res[k] = n
        return len(res)