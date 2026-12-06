import bisect
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res = []
        for n in nums:
            k = bisect.bisect_left(res, n)
            if k == len(res):
                res.append(n)
            else:
                res[k] = n
        return len(res)