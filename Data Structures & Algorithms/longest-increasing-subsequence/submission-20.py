import bisect
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        sol = []
        for n in nums:
            k = bisect.bisect_left(sol, n)
            if k == len(sol):
                sol.append(n)
            else:
                sol[k] = n
        return len(sol)