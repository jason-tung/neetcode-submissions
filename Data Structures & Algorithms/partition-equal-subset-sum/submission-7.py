class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums) / 2
        if target % 1:
            return False
        cur = 0
        d = {}
        def dfs(i):
            nonlocal cur
            if i == len(nums):
                if cur == target:
                    return True
                return False
            if (i, cur) not in d:
                d[(i, cur)] = False
                cur += nums[i]
                if dfs(i+1):
                    d[(i, cur - nums[i])] |= True
                cur -= nums[i]
                if dfs(i+1):
                    d[(i, cur)] |= True
            return d[(i, cur)]
        return dfs(0)

            