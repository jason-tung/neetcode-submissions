class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = {}
        def sol(i, parent):
            if i == len(nums):
                return 0
            if (i, parent) not in dp:
                if parent < nums[i]:
                    dp[(i, parent)] = max(1 + sol(i+1, nums[i]), sol(i+1, parent))
                else:  
                    dp[(i, parent)] = sol(i+1,parent)
            return dp[(i, parent)]
        return sol(0, -math.inf)