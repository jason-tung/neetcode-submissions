class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
            d = defaultdict(int)
            def sol(i, tot):
                if i == len(nums):
                    return 1 if tot == target else 0
                if (i, tot) not in d:
                  d[(i, tot)] = sol(i+1, tot + nums[i]) + sol(i+1, tot - nums[i])
                return d[(i, tot)]
            return sol(0, 0)