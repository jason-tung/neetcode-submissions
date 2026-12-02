class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        run_prod = nums[0]
        res = [1] * n
        for i in range(n - 2,-1, -1):
            res[i] = nums[i + 1] * res[i + 1]
        for i in range(1, n):
            res[i] *= run_prod
            run_prod *= nums[i]
        return res