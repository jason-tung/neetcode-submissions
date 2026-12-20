import bisect
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        lis = []
        for n in nums:
            k = bisect.bisect_left(lis, n)
            if k == len(lis):
                lis.append(n)
            else:
                lis[k] = n 
        return len(lis)