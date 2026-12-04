class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums) / 2
        if target % 1:
            return False
        visited = set()
        def sol(i, tot):
            if i == len(nums):
                return not tot
            if (i, tot) not in visited:
                visited.add((i, tot))
                return sol(i+1, tot-nums[i]) or sol(i+1, tot)
            return False
        return sol(0, target)